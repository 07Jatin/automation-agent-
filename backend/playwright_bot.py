import urllib.parse
from playwright.async_api import async_playwright
from typing import List, Dict

async def search_jobs(job_title: str) -> Dict[str, List[str]]:
    results = {
        "linkedin": [],
        "indeed": []
    }
    encoded_title = urllib.parse.quote(job_title)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # LinkedIn Search (public view)
        linkedin_url = f"https://www.linkedin.com/jobs/search?keywords={encoded_title}"
        try:
            await page.goto(linkedin_url, wait_until="domcontentloaded", timeout=15000)
            # Find job links on the search results page
            job_links = await page.locator("a.base-card__full-link").evaluate_all(
                "elements => elements.map(e => e.href).slice(0, 5)"
            )
            results["linkedin"] = job_links
        except Exception as e:
            print(f"Error scraping LinkedIn: {e}")

        # Indeed Search
        indeed_url = f"https://www.indeed.com/jobs?q={encoded_title}"
        try:
            await page.goto(indeed_url, wait_until="domcontentloaded", timeout=15000)
            # Indeed structure can vary, looking for standard job title links
            job_links = await page.locator("a.jcs-JobTitle").evaluate_all(
                "elements => elements.map(e => e.href).slice(0, 5)"
            )
            results["indeed"] = job_links
        except Exception as e:
            print(f"Error scraping Indeed: {e}")

        await browser.close()

    return results
