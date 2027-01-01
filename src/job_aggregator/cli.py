import argparse
from job_aggregator.collector import DEFAULT_PLATFORMS, ENGINE_ADAPTERS, collect_jobs
from job_aggregator.exporter import export_to_excel
from job_aggregator.filters import filter_and_parse


def main() -> None:
    parser = argparse.ArgumentParser(description="Job Listing Aggregator CLI")
    parser.add_argument("--position", help="Job position (e.g., 'Cybersecurity Analyst')")
    parser.add_argument("--place", help="City / Country (e.g., 'Dubai, UAE')")
    parser.add_argument("--salary", default="", help="Salary keyword (e.g., '15000 AED' or '12 LPA')")
    parser.add_argument("--days", type=int, default=7, help="Recency window in days (default: 7)")
    parser.add_argument(
        "--engines",
        default="duckduck",
        help="Comma-separated engines: google,microsoft,duckduck,yandex",
    )
    parser.add_argument(
        "--platforms",
        default=",".join(DEFAULT_PLATFORMS),
        help="Comma-separated platforms: linkedin,indeed,naukri,glassdoor,wellfound,bayt,gulftalent,ats,company",
    )
    parser.add_argument("--pages", type=int, default=2, help="Pages per engine (default: 2)")
    args = parser.parse_args()

    position = args.position or input("Job Position: ").strip()
    place = args.place or input("Place (City, Country): ").strip()
    engines_raw = args.engines if args.position else (
        input(f"Search engines [{', '.join(ENGINE_ADAPTERS)}] (default duckduck): ").strip() or "duckduck"
    )
    platforms_raw = args.platforms if args.position else (
        input(f"Platforms [{', '.join(DEFAULT_PLATFORMS)}]: ").strip() or ",".join(DEFAULT_PLATFORMS)
    )

    engines = [e.strip().lower() for e in engines_raw.split(",") if e.strip()]
    platforms = [p.strip().lower() for p in platforms_raw.split(",") if p.strip()]

    raw = collect_jobs(
        position=position,
        place=place,
        salary=args.salary,
        days=args.days,
        engines=engines,
        platforms=platforms,
        max_pages=args.pages,
    )
    print(f"[*] Collected {len(raw)} raw results.")

    rows = filter_and_parse(raw, position, place)
    print(f"[*] Kept {len(rows)} relevant listings.")

    out_file = export_to_excel(rows, position)
    print(f"[+] Saved Excel report: {out_file}")


if __name__ == "__main__":
    main()

