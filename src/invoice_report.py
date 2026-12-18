import json
from pathlib import Path
import pandas as pd

# TODO 5: Import normalize_text and calculate_line_total from src.billing_helpers
from src.billing_helpers import normalize_text, calculate_line_total

def generate_billing_report(csv_path: str | Path, output_path: str | Path) -> dict:
    """
    Read invoice records from csv_path, keep valid approved invoices, calculate
    line totals using billing_helpers, save summary JSON to output_path, and return it.

    Rules:
    1. Normalize 'status' with normalize_text() and keep only 'approved'.
    2. Drop rows missing 'carrier', 'weight_kg', 'rate_per_kg', or 'fuel_surcharge_pct'.
    3. Keep only rows where weight_kg > 0 and rate_per_kg > 0.
    4. Compute 'line_total' for each row using calculate_line_total().
    5. Return and save JSON with exact keys:
       - total_approved_invoices (int)
       - grand_total (float, rounded to 2 decimals)
       - highest_invoice_id (str)
       - by_carrier (dict mapping carrier -> {"invoice_count": int, "total_amount": float})
    """
    # TODO 6: Load csv_path into a DataFrame
    df = pd.read_csv(csv_path)

    # TODO 7: Filter approved status, missing required fields, and positive weight/rate
    df = df.dropna(subset = ["status", "carrier", "weight_kg", "rate_per_kg", "fuel_surcharge_pct"])
    df["status"] = df["status"].apply(normalize_text)
    df = df[df["status"] == "approved"]
    df = df[df["weight_kg"] > 0]
    df = df[df["rate_per_kg"] > 0]

    # TODO 8: Add 'line_total' column using calculate_line_total()
    df["line_total"] = df.apply(
        lambda row: calculate_line_total(
            row["weight_kg"],
            row["rate_per_kg"],
            row["fuel_surcharge_pct"]
        ),
        axis=1,
    )

    # TODO 9: Compute summary metrics and by_carrier breakdown (native Python types)
    total_approved_invoices = int(len(df))
    grand_total = round(float(df["line_total"].sum()), 2)
    highest_invoice_id = str(df.loc[df["line_total"].idxmax(), "invoice_id"])
    
    by_carrier = {}
    for carrier, group in df.groupby("carrier"):
        by_carrier[carrier] = {
            "invoice_count": int(len(group)),
            "total_amount": round(float(group["line_total"].sum()),2),
            
        }
        
    
    summary = {
            "total_approved_invoices" : total_approved_invoices,                                                                                                                              
            "grand_total" : grand_total,                                                                                                                                          
            "highest_invoice_id" : highest_invoice_id,                                                                                                                                         
            "by_carrier" : by_carrier,
        }

    # TODO 10: Write summary to output_path as formatted JSON and return it
    with open(output_path, "w", encoding="utf-8") as f:                                                                                                                    
        json.dump(summary, f, indent=2)   
    return summary

if __name__ == "__main__":
    report = generate_billing_report("data/invoices.csv", "billing_summary.json")
    print(json.dumps(report, indent=2))
