# Job Listing Aggregator CLI

A cross-platform (**Kali Linux** & **Windows**) command-line tool that collects latest public job listings matching your criteria from **LinkedIn**, **Indeed**, **Naukri**, and **company career websites**, filters out irrelevant results, deduplicates links, and exports a report to **Excel (`.xlsx`)**.

## Output Columns
- `Job Position`
- `Company`
- `Place`
- `Salary Details`
- `Date Collected`
- `Source` (`LinkedIn`, `Indeed`, `Naukri`, or `Company / Web`)
- `Apply Link`

---

## Installation

### Kali Linux / macOS
```bash
git clone [https://github.com/](https://github.com/)<your-username>/job-listing-aggregator.git
cd job-listing-aggregator
python3 -m venv .venv
source .venv/bin/acti

PowerShell
git clone [https://github.com/](https://github.com/)<your-username>/job-listing-aggregator.git
cd job-listing-aggregator
python -m venv .venv
.venv\Scripts\Activate.ps1

Interactive Mode
Kali Linux:
PYTHONPATH=src python3 -m job_aggregator.cli

Windows (PowerShell)
$env:PYTHONPATH="src"; python -m job_aggregator.cli


Direct CLI Mode
PYTHONPATH=src python3 -m job_aggregator.cli \
  --position "Cybersecurity Analyst" \
  --place "Dubai, UAE" \
  --salary "AED" \
  --days 7 \
  --platforms "linkedin,indeed,naukri,company"

  Windows (PowerShell)
  $env:PYTHONPATH="src"; python -m job_aggregator.cli --position "Cybersecurity Analyst" --place "Dubai, UAE" --salary "AED" --days 7 --platforms "linkedin,indeed,naukri,company"

  
pip install -r requirements.txtvate
pip install -r requirements.txt
