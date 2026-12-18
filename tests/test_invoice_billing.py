import json
from pathlib import Path
import pytest
from src.billing_helpers import calculate_line_total, normalize_text
from src.invoice_report import generate_billing_report


INVOICES_CSV = Path(__file__).resolve().parent.parent / "data" / "invoices.csv"


def test_normalize_text():
    assert normalize_text("  Approved ") == "approved"
    assert normalize_text("PENDING") == "pending"
    assert normalize_text(None) == ""


def test_calculate_line_total_valid():
    assert calculate_line_total(20.0, 50.0, 10.0) == pytest.approx(1100.0)
    assert calculate_line_total(15.0, 40.0, 5.0) == pytest.approx(630.0)


def test_calculate_line_total_invalid_raises():
    with pytest.raises(ValueError):
        calculate_line_total(-5.0, 45.0, 10.0)
    with pytest.raises(ValueError):
        calculate_line_total(12.0, 0.0, 10.0)


def test_generate_billing_report(tmp_path: Path):
    output_file = tmp_path / "billing_summary.json"
    result = generate_billing_report(INVOICES_CSV, output_file)

    assert output_file.exists()
    saved = json.loads(output_file.read_text(encoding="utf-8"))
    assert saved == result

    assert result["total_approved_invoices"] == 4
    assert result["grand_total"] == pytest.approx(3600.0, abs=0.01)
    assert result["highest_invoice_id"] == "INV-208"

    carriers = result["by_carrier"]
    assert set(carriers.keys()) == {"BlueDart", "Delhivery", "DTDC"}
    assert carriers["BlueDart"] == {"invoice_count": 2, "total_amount": pytest.approx(1760.0)}
    assert carriers["Delhivery"] == {"invoice_count": 1, "total_amount": pytest.approx(630.0)}
    assert carriers["DTDC"] == {"invoice_count": 1, "total_amount": pytest.approx(1210.0)}
