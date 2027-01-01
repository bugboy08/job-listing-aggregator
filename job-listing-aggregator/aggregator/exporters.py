import os
import pandas as pd
from aggregator.models import JobListing

def export_excel(jobs: list[JobListing], output_path: str) -> int:
    new_df = pd.DataFrame([j.to_dict() for j in jobs])
    if os.path.exists(output_path):
        existing_df = pd.read_excel(output_path)
        combined = pd.concat([existing_df, new_df], ignore_index=True)
    else:
        combined = new_df

    if not combined.empty:
        combined["_k_title"] = combined["title"].astype(str).str.lower().str.strip()
        combined["_k_comp"] = combined["company"].astype(str).str.lower().str.strip()
        combined = combined.drop_duplicates(subset=["_k_title", "_k_comp"], keep="first")
        combined = combined.drop(columns=["_k_title", "_k_comp"])

    combined.to_excel(output_path, index=False, engine="openpyxl")
    return len(combined)
