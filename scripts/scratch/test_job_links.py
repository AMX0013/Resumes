import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Test 1: What does https://www.ust.com/jobs/10000005805 do?
        print("Testing https://www.ust.com/jobs/10000005805 ...")
        resp = await page.goto("https://www.ust.com/jobs/10000005805", wait_until="load")
        print("Status:", resp.status)
        print("Final URL:", page.url)
        content = await page.content()
        print("Title:", await page.title())
        print("Page length:", len(content))

        # Test 2: Ripplehire with jobid 65032
        rh_url_1 = "https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE#detail/job/65032"
        print(f"\nTesting {rh_url_1} ...")
        await page.goto(rh_url_1, wait_until="networkidle")
        await page.wait_for_timeout(3000)
        print("Final URL:", page.url)
        print("Title:", await page.title())
        text = await page.inner_text("body")
        print("Snippet of text in Ripplehire:", text[:300])

        # Test 3: Ripplehire with apply
        rh_url_2 = "https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE#apply/job/65032"
        print(f"\nTesting {rh_url_2} ...")
        await page.goto(rh_url_2, wait_until="networkidle")
        await page.wait_for_timeout(3000)
        print("Final URL:", page.url)
        text2 = await page.inner_text("body")
        print("Snippet of text in Ripplehire apply:", text2[:300])

        # Test 4: How does ust.com/en/jobsearch link to the job?
        print("\nChecking ust.com/en/jobsearch direct click...")
        await page.goto("https://www.ust.com/en/jobsearch", wait_until="networkidle")
        await page.wait_for_timeout(4000)
        links = await page.eval_on_selector_all("a", "elements => elements.map(e => ({ text: e.innerText.trim(), href: e.href })).filter(e => e.href.includes('job') || e.href.includes('ripplehire'))")
        print(f"Found {len(links)} job links on jobsearch page:")
        for l in links[:10]:
            print("  ", l)

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
