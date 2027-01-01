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
source .venv/bin/activate
pip install -r requirements.txt
