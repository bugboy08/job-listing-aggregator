import feedparser
from jobspy import scrape_jobs
from aggregator.models import JobListing

def fetch_jobspy(role: str, location: str, country: str, sites: list[str], limit: int, hours: int) -> list[JobListing]:
    raw = scrape_jobs(
        site_name=sites,
        search_term=role,
        location=location,
        results_wanted=limit,
        hours_old=hours,
        country_indeed=country,
        fetch_description=True,
    )
    if raw is None or raw.empty:
        return []

    listings: list[JobListing] = []
    for _, row in raw.iterrows():
        listings.append(
            JobListing(
                source=str(row.get("site", "jobspy")),
                title=str(row.get("title", "")).strip(),
                company=str(row.get("company", "")).strip(),
                location=str(row.get("location", "")).strip(),
                date_posted=str(row.get("date_posted", "")),
                job_type=str(row.get("job_type", "")),
                salary_min=str(row.get("min_amount", "")),
                salary_max=str(row.get("max_amount", "")),
                currency=str(row.get("currency", "")),
                job_url=str(row.get("job_url", "")).strip(),
                description=str(row.get("description", "")),
            )
        )
    return listings

def fetch_rss(feeds: list[str], role_query: str) -> list[JobListing]:
    query = role_query.lower().strip()
    listings: list[JobListing] = []
    for url in feeds:
        parsed = feedparser.parse(url)
        source_name = parsed.feed.get("title", "rss")
        for entry in parsed.entries:
            title = str(entry.get("title", "")).strip()
            summary = str(entry.get("summary", "")).strip()
            if query and query not in f"{title} {summary}".lower():
                continue
            listings.append(
                JobListing(
                    source=f"rss:{source_name}",
                    title=title,
                    company=str(entry.get("author", source_name)),
                    location="RSS / Remote",
                    date_posted=str(entry.get("published", "")),
                    job_type="",
                    salary_min="",
                    salary_max="",
                    currency="",
                    job_url=str(entry.get("link", "")).strip(),
                    description=summary,
                )
            )
    return listings
