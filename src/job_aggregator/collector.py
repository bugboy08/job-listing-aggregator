import os
import time
from typing import Callable
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
}

PLATFORM_SITES: dict[str, str] = {
    "linkedin": "site:linkedin.com/jobs",
    "indeed": "(site:indeed.com OR site:indeed.ae OR site:in.indeed.com)",
    "naukri": "(site:naukri.com OR site:naukrigulf.com)",
    "glassdoor": "(site:glassdoor.com OR site:glassdoor.co.in)",
    "wellfound": "site:wellfound.com/jobs",
    "bayt": "site:bayt.com",
    "gulftalent": "site:gulftalent.com",
    "ats": "(site:greenhouse.io OR site:lever.co OR site:ashbyhq.com OR site:workdayjobs.com)",
    "company": (
        '(inurl:careers OR inurl:jobs OR intitle:"careers") '
        "-site:linkedin.com -site:indeed.com -site:naukri.com -site:glassdoor.com"
    ),
}

DEFAULT_PLATFORMS = ["linkedin", "indeed", "naukri", "glassdoor", "ats", "company"]


def build_query(
    position: str,
    place: str,
    salary: str,
    days: int,
    platforms: list[str],
) -> str:
    parts = [f'"{position}"', f'"{place}"']
    if salary:
        parts.append(f'"{salary}"')
    if days <= 1:
        parts.append('("today" OR "just posted" OR "24 hours")')
    elif days <= 7:
        parts.append('("days ago" OR "this week" OR "new")')

    site_clauses = [PLATFORM_SITES[p] for p in platforms if p in PLATFORM_SITES]
    if site_clauses:
        parts.append(f"({' OR '.join(site_clauses)})")
    return " ".join(parts)


def _fetch_duckduckgo(query: str, max_pages: int) -> list[dict]:
    results: list[dict] = []
    url = "https://html.duckduckgo.com/html/"

    for page in range(max_pages):
        try:
            resp = requests.post(
                url,
                data={"q": query, "s": str(page * 30)},
                headers=HEADERS,
                timeout=15,
            )
            if resp.status_code == 429:
                print("[!] DuckDuckGo rate-limited (429). Stopping engine.")
                break
            resp.raise_for_status()
        except requests.RequestException as exc:
            print(f"[!] DuckDuckGo error on page {page + 1}: {exc}")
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
                "engine": "duckduck",
                "raw_title": title_el.get_text(strip=True),
                "link": title_el.get("href", "").strip(),
                "snippet": snippet_el.get_text(strip=True) if snippet_el else "",
            })
        time.sleep(3)

    return results


def _fetch_google_provider(query: str, max_pages: int) -> list[dict]:
    """Adapter for a configured Google SERP provider (Custom Search JSON API is retired)."""
    api_key = os.getenv("SERPER_API_KEY", "").strip()
    if not api_key:
        print("[!] Google adapter skipped: set SERPER_API_KEY (or wire your own provider).")
        return []

    results: list[dict] = []
    for page in range(1, max_pages + 1):
        try:
            resp = requests.post(
                "https://google.serper.dev/search",
                headers={"X-API-KEY": api_key, "Content-Type": "application/json"},
                json={"q": query, "page": page, "num": 10},
                timeout=15,
            )
            resp.raise_for_status()
            data = resp.json()
        except requests.RequestException as exc:
            print(f"[!] Google provider error on page {page}: {exc}")
            break

        for item in data.get("organic", []):
            results.append({
                "engine": "google",
                "raw_title": item.get("title", ""),
                "link": item.get("link", ""),
                "snippet": item.get("snippet", ""),
            })
    return results


def _fetch_microsoft_provider(query: str, max_pages: int) -> list[dict]:
    """Placeholder adapter for Microsoft/Bing (legacy Bing Search APIs retired Aug 2025)."""
    endpoint = os.getenv("MICROSOFT_SEARCH_ENDPOINT", "").strip()
    if not endpoint:
        print("[!] Microsoft adapter skipped: legacy Bing Search API is retired; configure MICROSOFT_SEARCH_ENDPOINT.")
        return []
    return []


def _fetch_yandex_provider(query: str, max_pages: int) -> list[dict]:
    """Placeholder adapter for Yandex search results (requires authorized endpoint/proxy)."""
    endpoint = os.getenv("YANDEX_SEARCH_ENDPOINT", "").strip()
    if not endpoint:
        print("[!] Yandex adapter skipped: configure YANDEX_SEARCH_ENDPOINT for programmatic queries.")
        return []
    return []


ENGINE_ADAPTERS: dict[str, Callable[[str, int], list[dict]]] = {
    "google": _fetch_google_provider,
    "microsoft": _fetch_microsoft_provider,
    "duckduck": _fetch_duckduckgo,
    "yandex": _fetch_yandex_provider,
}


def collect_jobs(
    position: str,
    place: str,
    salary: str,
    days: int,
    engines: list[str],
    platforms: list[str],
    max_pages: int = 2,
) -> list[dict]:
    query = build_query(position, place, salary, days, platforms)
    all_results: list[dict] = []

    for engine in engines:
        key = engine.strip().lower()
        adapter = ENGINE_ADAPTERS.get(key)
        if not adapter:
            print(f"[!] Unknown search engine '{engine}', skipping.")
            continue
        print(f"[*] Engine={key} | Query={query}")
        all_results.extend(adapter(query, max_pages))

    return all_results
