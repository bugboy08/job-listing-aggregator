import argparse
from job_aggregator.collector import build_query, fetch_ddg_results
from job_aggregator.filters import filter_and_parse
from job_aggregator.exporter import export_to_excel

def main():
    parser = argparse.ArgumentParser(description="Job Listing Aggregator CLI")
    parser.add_argument("--position", help="Job position (e.g., 'Cybersecurity Analyst')")
    parser.add_argument("--place", help="City / Country (e.g., 'Dubai, UAE')")
    parser.add_argument("--salary", default="", help="Salary keyword (e.g., '15000 AED' or '12 LPA')")
    parser.add_argument("--days", type=int, default=7, help="Recency window in days (default: 7)")
    parser.add_argument(
        "--platforms",
        default="linkedin,indeed,naukri,company",
        help="Comma-separated sources: linkedin,indeed,naukri,company",
    )
    parser.add_argument("--pages", type=int, default=2, help="Search pages per run (default: 2)")
    args = parser.parse_args()

    position = args.position or input("Job Position: ").strip()
    place = args.place or input("Place (City, Country): ").strip()
    salary = args.salary if args.position else input("Salary keyword (optional): ").strip()
    days_input = str(args.days) if args.position else (input("Max days old [1/7/30, default 7]: ").strip() or "7")
    days = int(days_input) if days_input.isdigit() else 7
    platforms = [p.strip().lower() for p in args.platforms.split(",") if p.strip()]

    query = build_query(position, place, salary, days, platforms)
    print(f"\n[*] Query: {query}")

    raw = fetch_ddg_results(query, max_pages=args.pages)
    print(f"[*] Fetched {len(raw)} raw results.")

    rows = filter_and_parse(raw, position, place)
    print(f"[*] Kept {len(rows)} relevant listings after filtering.")

    out_file = export_to_excel(rows, position)
    print(f"[+] Excel report saved: {out_file}")

if __name__ == "__main__":
    main()
