# job-listing-aggregator
job listing
job-listing-aggregator/
├── .gitignore
├── requirements.txt
├── README.md                 # Complete User Manual (Kali & Windows)
├── outputs/                  # Generated .xlsx reports are saved here
└── src/
    └── job_aggregator/
        ├── __init__.py
        ├── cli.py            # Cross-platform CLI entry point (flags + prompts)
        ├── collector.py      # Query builder (Indeed/LinkedIn/Naukri/company) + fetcher
        ├── filters.py        # Recency filter, relevance filter & salary extractor
        └── exporter.py       # Deduplicates & exports formatted Excel (.xlsx)
