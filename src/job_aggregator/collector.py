import time
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}

PLATFORM_SITES = {
    "linkedin": "site:linkedin.com/jobs",
    "indeed": "site:indeed.com OR site:indeed.ae OR site:in.indeed.com",
    "naukri": "site:naukri.com OR site:naukrigulf.com",
    "company": '(inurl:careers OR inurl:jobs OR intitle:"careers") -site:linkedin.com -site:indeed.com -site:naukri.com',
}

def build_query(position: str, place: str, salary: str, days: int, platforms: list[str]) -> str:
    parts = [f'"{position}"', f'"{place}"']
    if salary:
        parts.append(f'"{salary}"')
    if days <= 1:
        parts.append('("today" OR "just posted" OR "24 hours")')
    elif days <= 7:
        parts.append('("days ago" OR "this week" OR "new")')

    site_filters = [PLATFORM_SITES[p] for p in platforms if p in PLATFORM_SITES]
    if site_filters:
        parts.append(f'({" OR ".join(site_filters)})')

    return " ".join(parts)

def fetch_ddg_results(query: str, max_pages: int = 2) -> list[dict]:
    """Fetches public search results from DuckDuckGo HTML with rate limiting."""
    results = []
    url = "https://html.duckduckgo.com/html/"

    for page in range(max_pages):
        payload = {"q": query, "s": str(page * 30)}
        try:
            resp = requests.post(url, data=payload, headers=HEADERS, timeout=15)
            if resp.status_code == 429:
                print("[!] Rate limited (429). Waiting 10s and stopping safely...")
                time.sleep(10)
                break
            resp.raise_for_status()
        except requests.RequestException as e:
            print(f"[!] Request error on page {page + 1}: {e}")
            break

        soup = BeautifulSoup(resp.text, "html.parser")
        items = soup.select(".result__body")
        if not items:
            break

        for item in items:
            title_el = item.select_one(".result__a")
            snippet_el = item.select_one(".result__snippet")
            if not title_el:
                continue
            results.append({
                "raw_title": title_el.get_text(strip=True),
                "link": title_el.get("href", "").strip(),
                "snippet": snippet_el.get_text(strip=True) if snippet_el else "",
            })

        time.sleep(3)

    return results
