"""Finds jobs in the candidate's own logged-in accounts, headless, with the browser profile the job-apply service names.

    python discover_cli.py run < request.json

The request (JSON on stdin): the profile directory, optional search queries (otherwise they are built from word permutations),
the LinkedIn location id, how many postings each source may list, how many posting pages may be opened in all, and the
LinkedIn job ids already stored (those are not opened again). The last line of output is the result: a status, one entry per
source, the postings found, and every id seen.

The net is cast wide on purpose: search queries are permutations of role words, and a card is opened only when its title or
snippet matches a broad role pattern. Fit scoring decides what is worth applying to; this step only decides what to read.

Nothing is applied for, submitted, or sent. A page that asks for a login or a security check stops the LinkedIn sources it
meets, and the result says needs_you. Nothing here tries to pass such a check.
"""

import json
import random
import re
import sys
import time
from itertools import product
from urllib.parse import parse_qs, quote_plus, urlparse

from playwright.sync_api import sync_playwright

LINKEDIN = "https://www.linkedin.com"
RECOMMENDED = f"{LINKEDIN}/jobs/collections/recommended/"
ALERTS = f"{LINKEDIN}/jobs/alerts/"
HIRING_CAFE = "https://hiringcafe.com/"

# Word permutations: each stack word is combined with each role noun, most useful first.
STACK_WORDS = ["", "backend", "full stack", "platform", "distributed systems", "AI", "python", "typescript", "infrastructure"]
ROLE_NOUNS = ["software engineer", "software developer", "swe", "backend engineer", "full stack developer"]

# A card is read when its text has a role word followed by an engineering noun, or the abbreviation on its own.
ROLE_PATTERN = re.compile(
    r"\b(software|backend|back[- ]end|full[- ]?stack|platform|distributed|infrastructure|ai|ml|machine learning|systems?|"
    r"data|cloud|site reliability|sre|devops)\b.{0,40}?\b(engineers?|engineering|developers?|swe|sde)\b|\b(swe|sde)\b",
    re.I,
)
# Titles that are never this candidate's roles, even when they carry a role word.
OFF_ROLE = re.compile(r"\b(intern|internship|sales|recruiter|nurse|driver|account executive|marketing|accountant)\b", re.I)

JOB_VIEW = re.compile(r"/jobs/view/(\d+)")
CURRENT_JOB = re.compile(r"currentJobId=(\d+)")
CHALLENGE_URL = re.compile(r"/authwall|/checkpoint|/uas/login|/login")
CHALLENGE_TEXT = re.compile(r"quick security check|security verification|verify you are human|just a moment", re.I)

DETAIL = r"""() => {
  const body = (document.body && document.body.innerText) || '';
  const parts = (document.title || '').split(' | ').map(s => s.trim());
  const title = parts[0] || '';
  const company = parts.length >= 3 ? parts[1] : '';
  const lines = body.split('\n').map(s => s.trim()).filter(Boolean);
  const at = lines.indexOf(title);
  let location = '';
  for (const line of lines.slice(at + 1, at + 12)) {
    if (line.includes('·')) { location = line.split('·')[0].trim(); break; }
  }
  const start = lines.findIndex(l => /^About the job$/i.test(l));
  let description = '';
  if (start >= 0) {
    const rest = lines.slice(start + 1);
    const stop = rest.findIndex(l => /^(Show more|Show less|Set alert for similar jobs|People you can reach out to|Meet the hiring team)/i.test(l));
    description = rest.slice(0, stop > 0 ? stop : 200).join('\n');
  }
  const external = [...document.querySelectorAll('a[href*="/safety/go/"]')].map(a => a.href);
  const easy = [...document.querySelectorAll('button, a')].some(e => /easy apply/i.test(e.innerText || e.getAttribute('aria-label') || ''));
  const closed = /no longer accepting applications|no longer available/i.test(body);
  return {title, company, location, description: description.slice(0, 8000), external: external.slice(0, 3), easy_apply: easy, closed};
}"""

LIST_LINKS = "() => [...document.querySelectorAll('a[href]')].map(a => ({href: a.href, text: (a.innerText || '').slice(0, 300)}))"
SCROLL = """() => {
  const list = document.querySelector('.jobs-search-results-list') || document.querySelector('main');
  if (list) list.scrollTop = list.scrollHeight;
  window.scrollTo(0, document.body.scrollHeight);
}"""
ALERT_LINKS = """() => [...document.querySelectorAll('[role="dialog"] a[href], .artdeco-modal a[href]')].map(a => a.href)"""


class Challenge(Exception):
    """The site asked for a login or a security check. The source stops here, and nothing tries to pass the check."""


def pause(low=2.0, high=4.0):
    time.sleep(random.uniform(low, high))


def permutations(limit):
    """Role queries from every stack word and role noun pair, the bare noun first, then the rest in order."""
    queries = []
    for stack, noun in product(STACK_WORDS, ROLE_NOUNS):
        phrase = f"{stack} {noun}".strip()
        if phrase not in queries:
            queries.append(phrase)
    return queries[:limit]


def role_snippet(text):
    """True when a card's text reads like one of this candidate's roles."""
    return bool(ROLE_PATTERN.search(text)) and not OFF_ROLE.search(text)


def check_page(page):
    if CHALLENGE_URL.search(page.url) or CHALLENGE_TEXT.search(page.title() or ""):
        raise Challenge(urlparse(page.url).path)
    body = page.evaluate("() => (document.body && document.body.innerText || '').slice(0, 3000)")
    if CHALLENGE_TEXT.search(body):
        raise Challenge(urlparse(page.url).path)


def list_ids(page, budget):
    """Job ids on a results page, each with its listing text. Links name their posting; cards name it when they are opened."""
    for _ in range(6):
        page.evaluate(SCROLL)
        page.wait_for_timeout(1200)
    found = {}  # job id -> listing text
    for link in page.evaluate(LIST_LINKS):
        match = JOB_VIEW.search(link["href"]) or CURRENT_JOB.search(link["href"])
        if match:
            found.setdefault(match.group(1), link["text"])
    # Search results show their cards as buttons: opening a card puts its posting id in the address bar.
    cards = page.locator("div[role='button'][tabindex]")
    for index in range(min(cards.count(), budget * 3)):
        if len(found) >= budget:
            break
        card = cards.nth(index)
        box = card.bounding_box()
        if not box or box["x"] > 700 or box["width"] < 200:
            continue  # the results column is the left side of the page
        text = card.inner_text(timeout=2000).strip()
        if len(text) < 20 or not role_snippet(text):
            continue  # not a role this candidate wants: no posting page is opened for it
        card.click(timeout=5000)
        page.wait_for_timeout(1300)
        match = CURRENT_JOB.search(page.url)
        if match:
            found.setdefault(match.group(1), text)
    return dict(list(found.items())[:budget])


def results_ids(page, url, budget):
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(5000)
    check_page(page)
    return list_ids(page, budget)


def alert_urls(page, limit):
    page.goto(ALERTS, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(5000)
    check_page(page)
    urls = []
    for href in page.evaluate(ALERT_LINKS):
        if ("/jobs/search-results/" in href or "/jobs/search/" in href) and href not in urls:
            urls.append(href)
    return urls[:limit]


def read_job(page, job_id, source):
    page.goto(f"{LINKEDIN}/jobs/view/{job_id}/", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(3500)
    check_page(page)
    detail = page.evaluate(DETAIL)
    apply_url = None
    for href in detail["external"]:
        target = parse_qs(urlparse(href).query).get("url", [""])[0]
        if target.startswith("http") and "linkedin.com" not in urlparse(target).netloc:
            apply_url = target
            break
    if detail["closed"] or not detail["title"] or (apply_url is None and not detail["easy_apply"]):
        return None  # closed, or nothing the candidate can apply to from here
    return {
        "linkedin_id": job_id,
        "source": source,
        "source_url": f"{LINKEDIN}/jobs/view/{job_id}/",
        "title": detail["title"],
        "company": detail["company"],
        "location": detail["location"],
        "description": detail["description"],
        "apply_url": apply_url,
        "easy_apply": detail["easy_apply"] and apply_url is None,
    }


def hiring_cafe(page):
    page.goto(HIRING_CAFE, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(6000)
    body = page.evaluate("() => (document.body && document.body.innerText || '').slice(0, 3000)")
    if CHALLENGE_TEXT.search(page.title() or "") or CHALLENGE_TEXT.search(body):
        return {
            "status": "needs_you",
            "reason": "Hiring Cafe shows a Cloudflare check. Open hiringcafe.com once in a visible window with this profile and pass "
                      "it; the clearance is kept in the profile.",
        }
    return {"status": "not_built", "reason": "Hiring Cafe answers, but its recommendation and alert pages are not read yet."}


def run(request):
    profile = request["profile_dir"]
    queries = request.get("queries") or permutations(int(request.get("max_queries", 6)))
    geo_id = str(request.get("geo_id") or "103644278")
    per_source = int(request.get("max_per_source", 20))
    max_alerts = int(request.get("max_alerts", 8))
    max_details = int(request.get("max_details", 60))
    known = {str(job_id) for job_id in request.get("known_ids", [])}
    result = {"status": "ok", "queries": queries, "sources": {}, "jobs": [], "seen": []}
    listed = {}  # job id -> (source, listing text)

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=profile,
            headless=True,
            channel="chrome",
            args=["--no-first-run", "--no-default-browser-check"],
        )
        page = context.pages[0] if context.pages else context.new_page()
        try:
            def recommended():
                return results_ids(page, RECOMMENDED, per_source)

            def alerts():
                found = {}
                for url in alert_urls(page, max_alerts):
                    found.update(results_ids(page, url, per_source))
                return found

            def recent():
                found = {}
                for query in queries:
                    url = f"{LINKEDIN}/jobs/search/?keywords={quote_plus(query)}&geoId={geo_id}&f_TPR=r86400&sortBy=DD"
                    for job_id, text in results_ids(page, url, per_source).items():
                        found.setdefault(job_id, text)
                return found

            linkedin_stopped = False
            for name, collect in (("linkedin_recommended", recommended), ("linkedin_alerts", alerts), ("linkedin_recent_24h", recent)):
                if linkedin_stopped:
                    result["sources"][name] = {"status": "needs_you", "reason": "LinkedIn asked for a check earlier in this run"}
                    continue
                try:
                    found = collect()
                    result["sources"][name] = {"status": "ok", "listed": len(found)}
                    for job_id, text in found.items():
                        listed.setdefault(job_id, (name, text))
                except Challenge:
                    linkedin_stopped = True
                    result["status"] = "needs_you"
                    result["sources"][name] = {
                        "status": "needs_you",
                        "reason": "LinkedIn asked for a login or a security check. Open linkedin.com once in a visible window with "
                                  "this profile and clear it.",
                    }
                except Exception as error:  # one source failing does not stop the others
                    result["sources"][name] = {"status": "failed", "reason": f"{type(error).__name__}: {str(error)[:160]}"}

            opened = 0
            for job_id, (source, _text) in listed.items():
                result["seen"].append(job_id)
                if job_id in known or opened >= max_details or linkedin_stopped:
                    continue
                try:
                    job = read_job(page, job_id, source)
                except Challenge:
                    linkedin_stopped = True
                    result["status"] = "needs_you"
                    break
                except Exception:
                    continue  # one posting that will not load is skipped
                opened += 1
                if job:
                    result["jobs"].append(job)
                pause()
            result["sources"]["linkedin_postings_opened"] = opened

            result["sources"]["hiringcafe"] = hiring_cafe(page)
            if result["sources"]["hiringcafe"]["status"] == "needs_you":
                result["status"] = "needs_you"
        finally:
            context.close()
    return result


def main():
    if len(sys.argv) < 2 or sys.argv[1] != "run":
        raise SystemExit("usage: discover_cli.py run < request.json")
    request = json.load(sys.stdin)
    try:
        result = run(request)
    except Exception as error:  # the service always gets a result line
        result = {"status": "failed", "error": f"{type(error).__name__}: {str(error)[:300]}", "sources": {}, "jobs": [], "seen": []}
    # ASCII-escaped, so the console encoding never decides whether the result line can be written.
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
