from aggregator.models import JobListing

def build_caption(job: JobListing) -> str:
    tag_city = job.location.split(",")[0].replace(" ", "") if job.location else "Jobs"
    return (
        f"🚨 Hiring: {job.title}\n"
        f"🏢 {job.company or 'Company'}\n"
        f"📍 {job.location or 'Flexible'}\n"
        f"🔗 {job.job_url}\n"
        f"#Hiring #Jobs #{tag_city}"
    )

def normalize_and_dedupe(jobs: list[JobListing]) -> list[JobListing]:
    seen: set[tuple[str, str]] = set()
    cleaned: list[JobListing] = []
    for job in jobs:
        if not job.title or not job.job_url:
            continue
        key = (job.title.lower(), job.company.lower())
        if key in seen:
            continue
        seen.add(key)
        job.social_caption = build_caption(job)
        cleaned.append(job)
    return cleaned
