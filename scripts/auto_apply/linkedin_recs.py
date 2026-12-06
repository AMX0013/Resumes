"""Harvest software-engineer job links from LinkedIn's recommendations and an Easy Apply search, read-only.

Writes candidates to linkedin_candidates.json. Nothing is applied here.
"""
import asyncio, json, os, sys
sys.path.append(os.path.dirname(__file__))
from playwright.async_api import async_playwright
from autonomous_loop import AUTO_PROFILE_DIR, get_already_applied_urls
from greenhouse_orchestrator import is_matching_role

OUT = os.path.join(os.path.dirname(__file__), "linkedin_candidates.json")
SOURCES = [
    "https://www.linkedin.com/jobs/collections/recommended/",
    "https://www.linkedin.com/jobs/search/?keywords=software%20engineer&f_EA=true&f_TPR=r604800",
]
COLLECT = r"""() => {
    const out = [], seen = new Set();
    document.querySelectorAll('a[href*="/jobs/view/"], a[href*="currentJobId="]').forEach(a => {
        const m = a.href.match(/\/jobs\/view\/(\d+)/) || a.href.match(/currentJobId=(\d+)/);
        if (!m || seen.has(m[1])) return;
        const title = (a.innerText || '').trim().split(/\r?\n/)[0];
        if (!title) return;
        seen.add(m[1]);
        const card = a.closest('li, [data-view-name="job-card"], .scaffold-layout__list-item') || a.parentElement;
        const lines = (card ? card.innerText : '').split(/\r?\n/).map(s => s.trim()).filter(Boolean);
        const company = lines.find((l, i) => i > 0 && l !== title && !/ago|applicant|Easy Apply|connection/i.test(l)) || '';
        out.push({job_id: m[1], title, company, url: 'https://www.linkedin.com/jobs/view/' + m[1] + '/'});
    });
    return out;
}"""

async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(user_data_dir=AUTO_PROFILE_DIR, headless=False,
            channel="chrome", args=["--no-first-run", "--no-default-browser-check", "--start-maximized"])
        page = ctx.pages[0] if ctx.pages else await ctx.new_page()
        found = {}
        for source in SOURCES:
            await page.goto(source, wait_until="domcontentloaded", timeout=60000)
            await page.wait_for_timeout(6000)
            for _ in range(8):
                await page.mouse.move(400, 450)
                await page.mouse.wheel(0, 1400)
                await page.wait_for_timeout(1200)
            for job in await page.evaluate(COLLECT):
                found.setdefault(job["job_id"], job)
            print(f"[recs] {source[:60]}... total so far {len(found)}")
        applied = get_already_applied_urls()
        keep = [j for j in found.values()
                if is_matching_role(j["title"], "") and j["url"].split("?")[0] not in applied]
        with open(OUT, "w", encoding="utf-8") as handle:
            json.dump(keep, handle, indent=1, ensure_ascii=False)
        print(f"[recs] {len(found)} postings seen, {len(keep)} software-engineer roles not yet applied to -> {OUT}")
        await ctx.close()

asyncio.run(main())
