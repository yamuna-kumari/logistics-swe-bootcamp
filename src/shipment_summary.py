import json
from pathlib import Path
import numpy as np
import pandas as pd


def generate_shipment_summary(csv_path: str | Path, output_path: str | Path) -> dict:
    """
    Read shipment records from csv_path, clean invalid rows, compute transit metrics,
    write the summary dictionary to output_path as formatted JSON, and return it.

    Rules:
    1. Keep only rows where status is 'delivered' (case-insensitive, trimmed).
    2. Exclude rows with weight_kg <= 0 or missing dispatch_date / delivery_date.
    3. Compute transit_days = (delivery_date - dispatch_date) in integer days.
    4. Return and save JSON with exact keys:
       - total_valid_orders (int)
       - total_weight_kg (float, rounded to 2 decimals)
       - overall_avg_transit_days (float, rounded to 2 decimals)
       - delayed_order_ids (list[str] where transit_days > 3, preserving CSV order)
       - by_destination_city (dict mapping city -> {"order_count": int, "avg_transit_days": float})
    """
    # TODO 1: Load the CSV into a pandas DataFrame
    df = pd.read_csv(csv_path)
    

    # TODO 2: Clean status, weight_kg, and missing dates
    df["status"] = df["status"].str.strip().str.lower()
    df = df[df["status"] == "delivered"]
    df = df[df["weight_kg"] > 0]
    df = df.dropna(subset = ["dispatch_date", "delivery_date"])

    # TODO 3: Parse dates and calculate transit_days
    df["delivery_date"] = pd.to_datetime(df["delivery_date"])
    df["dispatch_date"] = pd.to_datetime(df["dispatch_date"])
    df["transit_days"] = (df["delivery_date"] - df["dispatch_date"]).dt.days
   
    

    # TODO 4: Build the summary dictionary (ensure native Python int/float types for JSON)
    total_valid_orders = int(len(df))
    total_weight_kg = round(float(df["weight_kg"].sum()), 2)
    overall_avg_transit_days = round(float(df["transit_days"].mean()), 2)
    delayed_order_ids = df[df["transit_days"] > 3]["order_id"].tolist()
    by_destination_city = {}
    for destination_city, group in df.groupby("destination_city"):
        by_destination_city[destination_city] = {
            "order_count": int(len(group)),
            "avg_transit_days": round(float(group["transit_days"].mean()), 2)
        }
    
    summary = {
        "total_valid_orders": total_valid_orders,
        "total_weight_kg": total_weight_kg,
        "overall_avg_transit_days": overall_avg_transit_days,
        "delayed_order_ids": delayed_order_ids,
        "by_destination_city": by_destination_city,
    }

    # TODO 5: Write summary to output_path as JSON and return summary
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    
    return summary


if __name__ == "__main__":
    result = generate_shipment_summary("data/shipments.csv", "summary.json")
    print(json.dumps(result, indent=2))