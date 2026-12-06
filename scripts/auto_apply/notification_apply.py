"""Apply to the roles named in LinkedIn notifications, reusing the loop's own apply code.

Reads the job notifications on the notifications page, opens each one's job search, collects the postings, and
hands each new one to autonomous_loop.process_job (Easy Apply or external ATS, with the resume in profile.json).
"""

import asyncio
import os
import sys

sys.path.append(os.path.dirname(__file__))
from playwright.async_api import async_playwright  # noqa: E402

from autonomous_loop import (  # noqa: E402
    AUTO_PROFILE_DIR,
    get_already_applied_urls,
    process_job,
)

PER_SEARCH_LIMIT = 10

NOTIFICATION_LINKS_JS = r"""() => {
    const hrefs = [];
    document.querySelectorAll('a[href*="/jobs/"]').forEach(a => {
        const container = a.closest('article, li, .nt-card-list__item, [data-finite-scroll-hotkey-item]') || a.parentElement;
        const text = (container ? container.innerText : a.innerText) || '';
        if (/new opportunities|is hiring for|Explore jobs in your network/i.test(text)) {
            hrefs.push(a.href);
        }
    });
    return [...new Set(hrefs)];
}"""

COLLECT_JOBS_JS = r"""(easyApplyFilter) => {
    // LinkedIn's result list has no stable card class, so each job is read from its title link.
    const results = [];
    const seen = new Set();
    // Cards link through /jobs/view/<id> or through ?currentJobId=<id> on the results page; both carry the id.
    document.querySelectorAll('a[href*="/jobs/view/"], a[href*="currentJobId="]').forEach(a => {
        const match = a.href.match(/\/jobs\/view\/(\d+)/) || a.href.match(/currentJobId=(\d+)/);
        if (!match || seen.has(match[1])) return;
        const title = (a.innerText || '').trim().split(/\r?\n/)[0];
        if (!title) return;
        seen.add(match[1]);
        const card = a.closest('li, [data-view-name="job-card"], .scaffold-layout__list-item') || a.parentElement;
        const lines = (card ? card.innerText : '').split(/\r?\n/).map(s => s.trim()).filter(Boolean);
        const company = lines.find((line, i) => i > 0 && line !== title && !/ago|applicant|Easy Apply|connection/i.test(line)) || 'Unknown';
        const isEasyApply = easyApplyFilter || (card && card.innerText || '').includes('Easy Apply');
        const url = 'https://www.linkedin.com/jobs/view/' + match[1] + '/';
        results.push({title, company, location: '', url, full_url: url, is_easy_apply: isEasyApply});
    });
    return results;
}"""


async def main():
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=AUTO_PROFILE_DIR,
            headless=False,
            channel="chrome",
            args=["--start-maximized", "--no-first-run", "--no-default-browser-check",
                  "--disable-blink-features=AutomationControlled"],
        )
        page = context.pages[0] if context.pages else await context.new_page()

        await page.goto("https://www.linkedin.com/notifications/", wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(6000)
        searches = await page.evaluate(NOTIFICATION_LINKS_JS)
        print(f"[Notify] Job notifications found: {len(searches)}")
        for href in searches:
            print(f"[Notify]   {href}")

        applied = get_already_applied_urls()
        seen = set()
        targets = []
        for href in searches:
            await page.goto(href, wait_until="domcontentloaded", timeout=45000)
            await page.wait_for_timeout(5000)
            # The list loads as it is scrolled, so scroll it to bring the lower postings in.
            for _ in range(5):
                await page.mouse.move(300, 450)
                await page.mouse.wheel(0, 1200)
                await page.wait_for_timeout(1200)
            jobs = await page.evaluate(COLLECT_JOBS_JS, "f_EA=true" in href)
            fresh = []
            for job in jobs:
                if job["url"] in applied or job["url"] in seen:
                    continue
                seen.add(job["url"])
                fresh.append(job)
            print(f"[Notify] {len(jobs)} postings on this search, {len(fresh)} new; taking {min(PER_SEARCH_LIMIT, len(fresh))}")
            targets.extend(fresh[:PER_SEARCH_LIMIT])

        print(f"[Notify] Applying to {len(targets)} postings")
        for index, job in enumerate(targets, 1):
            print(f"\n>>> {index}/{len(targets)}")
            try:
                # The search card's filters do not prove the posting is Easy Apply, so check the posting itself.
                await page.goto(job["full_url"], wait_until="domcontentloaded", timeout=45000)
                await page.wait_for_timeout(4000)
                job["is_easy_apply"] = await page.locator(
                    "button:has-text('Easy Apply'), button[aria-label*='Easy Apply']").count() > 0
                company = await page.evaluate(r"""() => {
                    const el = document.querySelector('.job-details-jobs-unified-top-card__company-name a, .job-details-jobs-unified-top-card__company-name, a[href*="/company/"]');
                    return el ? el.innerText.trim().split(/\n/)[0] : '';
                }""")
                if company:
                    job["company"] = company
                await process_job(context, page, job)
            except Exception as e:
                print(f"[!] Error on {job['title']} at {job['company']}: {type(e).__name__}: {e}")

        print("\n[Notify] Run completed.")
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
