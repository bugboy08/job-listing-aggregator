import re
from datetime import date

SALARY_PATTERN = re.compile(
    r"(?:AED|USD|INR|EUR|GBP|\$|₹)\s?\d[\d,\.]*(?:\s?[kK])?(?:\s?-\s?(?:AED|USD|INR|EUR|GBP|\$|₹)?\s?\d[\d,\.]*(?:\s?[kK])?)?"
    r"|\d[\d,\.]*\s?(?:LPA|lpa|k/month|per month|per year|/yr|/mo)",
    re.IGNORECASE,
)

EXCLUDED_WORDS = {"course", "certification", "training", "internship", "salary guide", "interview questions", "resume"}

def is_relevant(title: str, snippet: str, position: str) -> bool:
    combined = f"{title} {snippet}".lower()
    if any(bad in combined for bad in EXCLUDED_WORDS):
        return False
    # Require at least one keyword from the requested position
    keywords = [w for w in position.lower().split() if len(w) > 2]
    return any(k in combined for k in keywords) if keywords else True

def extract_salary(text: str) -> str:
    match = SALARY_PATTERN.search(text)
    return match.group(0).strip() if match else "Not specified"

def extract_company(title: str, link: str) -> str:
    if " at " in title:
        return title.split(" at ")[-1].split("|")[0].split("-")[0].strip()
    parts = re.split(r"\s[-|–]\s", title)
    if len(parts) >= 2:
        return parts[1].strip()
    match = re.search(r"https?://(?:www\.)?([^/]+)", link)
    return match.group(1) if match else "Unknown"

def detect_source(link: str) -> str:
    low = link.lower()
    if "linkedin.com" in low:
        return "LinkedIn"
    if "indeed." in low:
        return "Indeed"
    if "naukri" in low:
        return "Naukri"
    return "Company / Web"

def filter_and_parse(raw_results: list[dict], position: str, place: str, min_salary_kw: str = "") -> list[dict]:
    today = date.today().isoformat()
    cleaned = []

    for r in raw_results:
        title = r.get("raw_title", "")
        snippet = r.get("snippet", "")
        link = r.get("link", "")

        if not link.startswith("http"):
            continue
        if not is_relevant(title, snippet, position):
            continue

        salary = extract_salary(f"{title} {snippet}")
        if min_salary_kw and salary != "Not specified" and min_salary_kw.lower() not in salary.lower():
            continue

        cleaned.append({
            "Job Position": title,
            "Company": extract_company(title, link),
            "Place": place,
            "Salary Details": salary,
            "Date Collected": today,
            "Source": detect_source(link),
            "Apply Link": link,
        })

    return cleaned
