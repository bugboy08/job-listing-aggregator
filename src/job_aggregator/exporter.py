from datetime import datetime
from pathlib import Path
import pandas as pd

def export_to_excel(rows: list[dict], position: str, output_dir: str = "outputs") -> Path:
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    safe_pos = "_".join(position.lower().split())
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = Path(output_dir) / f"jobs_{safe_pos}_{timestamp}.xlsx"

    columns = [
        "Job Position", "Company", "Place", "Salary Details",
        "Date Collected", "Source", "Apply Link"
    ]
    df = pd.DataFrame(rows, columns=columns)
    df.drop_duplicates(subset=["Apply Link"], inplace=True)
    df.to_excel(out_path, index=False, engine="openpyxl")
    return out_path
