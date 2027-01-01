import argparse
import json
from pathlib import Path
from aggregator.fetchers import fetch_jobspy, fetch_rss
from aggregator.pipeline import normalize_and_dedupe
from aggregator.exporters import export_excel

def load_config() -> dict:
    cfg_path = Path(__file__).parent / "config" / "sources.json"
    return json.loads(cfg_path.read_text(encoding="utf-8"))

def main():
    cfg = load_config()
    parser = argparse.ArgumentParser(prog="job-aggregator", description="Free CLI job aggregator")
    sub = parser.add_subparsers(dest="command", required=True)

    run_p = sub.add_parser("run", help="Fetch, deduplicate, and export jobs to Excel")
    run_p.add_argument("--role", required=True)
    run_p.add_argument("--location", default=cfg["default_location"])
    run_p.add_argument("--country", default=cfg["default_country"])
    run_p.add_argument("--limit", type=int, default=cfg["default_limit"])
    run_p.add_argument("--hours", type=int, default=cfg["default_hours"])
    run_p.add_argument("--output", default="jobs_export.xlsx")

    args = parser.parse_args()
    if args.command == "run":
        jobs = fetch_jobspy(
            role=args.role,
            location=args.location,
            country=args.country,
            sites=cfg["sites"],
            limit=args.limit,
            hours=args.hours,
        )
        jobs.extend(fetch_rss(cfg.get("rss_feeds", []), args.role))
        unique_jobs = normalize_and_dedupe(jobs)
        total = export_excel(unique_jobs, args.output)
        print(f"Saved {total} total unique listings to {args.output}")

if __name__ == "__main__":
    main()
