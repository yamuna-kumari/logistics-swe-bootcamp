import json
from pathlib import Path
import pytest
from src.shipment_summary import generate_shipment_summary


SAMPLE_CSV = Path(__file__).resolve().parent.parent / "data" / "shipments.csv"


def test_summary_metrics_and_json_output(tmp_path: Path):
    output_file = tmp_path / "summary.json"
    result = generate_shipment_summary(SAMPLE_CSV, output_file)

    assert output_file.exists(), "Expected summary.json to be created on disk"
    saved = json.loads(output_file.read_text(encoding="utf-8"))
    assert saved == result, "Returned dict should match the saved JSON file"

    # ORD-105 (In Transit / missing date) and ORD-107 (weight -3.5) must be excluded
    assert result["total_valid_orders"] == 8
    assert result["total_weight_kg"] == pytest.approx(143.7, abs=0.01)
    assert result["overall_avg_transit_days"] == pytest.approx(2.75, abs=0.01)
    assert result["delayed_order_ids"] == ["ORD-102", "ORD-103", "ORD-109"]


def test_city_breakdown(tmp_path: Path):
    output_file = tmp_path / "summary.json"
    result = generate_shipment_summary(SAMPLE_CSV, output_file)

    cities = result["by_destination_city"]
    assert set(cities.keys()) == {"Bengaluru", "Delhi", "Hyderabad", "Mumbai"}

    assert cities["Delhi"]["order_count"] == 4
    assert cities["Delhi"]["avg_transit_days"] == pytest.approx(2.5, abs=0.01)

    assert cities["Bengaluru"]["order_count"] == 2
    assert cities["Bengaluru"]["avg_transit_days"] == pytest.approx(2.5, abs=0.01)

    assert cities["Hyderabad"]["order_count"] == 1
    assert cities["Hyderabad"]["avg_transit_days"] == pytest.approx(2.0, abs=0.01)

    assert cities["Mumbai"]["order_count"] == 1
    assert cities["Mumbai"]["avg_transit_days"] == pytest.approx(4.0, abs=0.01)