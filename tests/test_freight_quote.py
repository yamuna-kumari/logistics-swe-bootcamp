import json
from pathlib import Path
import pytest
from src.freight_quote import QuoteCalculator, QuoteValidationError, main


RATES_CSV = Path(__file__).resolve().parent.parent / "data" / "lane_rates.csv"


def test_standard_quote_above_minimum():
    calc = QuoteCalculator(RATES_CSV)
    quote = calc.calculate_quote("Delhi", "Mumbai", 50.0, "standard")

    assert quote["origin_city"] == "Delhi"
    assert quote["destination_city"] == "Mumbai"
    assert quote["weight_kg"] == 50.0
    assert quote["service_level"] == "standard"
    assert quote["base_freight_inr"] == pytest.approx(1600.0, abs=0.01)
    assert quote["fuel_surcharge_inr"] == pytest.approx(192.0, abs=0.01)
    assert quote["total_inr"] == pytest.approx(1792.0, abs=0.01)


def test_minimum_charge_applied_for_light_shipment():
    calc = QuoteCalculator(RATES_CSV)
    quote = calc.calculate_quote("Chandigarh", "Delhi", 10.0)

    assert quote["base_freight_inr"] == pytest.approx(350.0, abs=0.01)
    assert quote["fuel_surcharge_inr"] == pytest.approx(35.0, abs=0.01)
    assert quote["total_inr"] == pytest.approx(385.0, abs=0.01)


def test_express_quote_and_case_insensitive_cities():
    calc = QuoteCalculator(RATES_CSV)
    quote = calc.calculate_quote(" delhi ", "BENGALURU", 30.0, "Express")

    assert quote["origin_city"] == "Delhi"
    assert quote["destination_city"] == "Bengaluru"
    assert quote["service_level"] == "express"
    assert quote["base_freight_inr"] == pytest.approx(1800.0, abs=0.01)
    assert quote["fuel_surcharge_inr"] == pytest.approx(216.0, abs=0.01)
    assert quote["total_inr"] == pytest.approx(2016.0, abs=0.01)


def test_validation_errors():
    calc = QuoteCalculator(RATES_CSV)

    with pytest.raises(QuoteValidationError):
        calc.calculate_quote("Delhi", "Mumbai", 0)

    with pytest.raises(QuoteValidationError):
        calc.calculate_quote("Delhi", "Mumbai", 20, "overnight")

    with pytest.raises(QuoteValidationError):
        calc.calculate_quote("Jaipur", "Pune", 20)


def test_missing_rates_file_raises(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        QuoteCalculator(tmp_path / "does_not_exist.csv")


def test_cli_main_success_and_output_file(tmp_path: Path, capsys):
    out_file = tmp_path / "quote.json"
    exit_code = main(
        [
            "--origin",
            "Delhi",
            "--destination",
            "Mumbai",
            "--weight",
            "50",
            "--rates",
            str(RATES_CSV),
            "--output",
            str(out_file),
        ]
    )

    assert exit_code == 0
    captured = capsys.readouterr()
    printed = json.loads(captured.out)
    assert printed["total_inr"] == pytest.approx(1792.0, abs=0.01)

    saved = json.loads(out_file.read_text(encoding="utf-8"))
    assert saved == printed


def test_cli_main_validation_error_returns_nonzero(capsys):
    exit_code = main(
        [
            "--origin",
            "Jaipur",
            "--destination",
            "Pune",
            "--weight",
            "20",
            "--rates",
            str(RATES_CSV),
        ]
    )

    assert exit_code == 1
    captured = capsys.readouterr()
    assert "Unsupported route" in (captured.out + captured.err)
