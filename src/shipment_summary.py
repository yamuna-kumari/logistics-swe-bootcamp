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

    # TODO 2: Clean status, weight_kg, and missing dates

    # TODO 3: Parse dates and calculate transit_days

    # TODO 4: Build the summary dictionary (ensure native Python int/float types for JSON)

    # TODO 5: Write summary to output_path as JSON and return summary
    raise NotImplementedError("Implement generate_shipment_summary")


if __name__ == "__main__":
    result = generate_shipment_summary("data/shipments.csv", "summary.json")
    print(json.dumps(result, indent=2))