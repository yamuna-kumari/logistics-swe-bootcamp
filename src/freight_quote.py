import argparse
import json
from pathlib import Path
import pandas as pd



class QuoteValidationError(ValueError):
    pass

class QuoteCalculator:
    """Calculate freight quotes from a lane rates CSV table."""

    def __init__(self, rates_csv: str | Path) -> None:
        
        rates_path = Path(rates_csv)

        if not rates_path.is_file():
            raise FileNotFoundError(f"Rates file not found: {rates_path}")
        self.rates_df = pd.read_csv(rates_path)

    def calculate_quote(
        self,
        origin: str,
        destination: str,
        weight_kg: float,
        service_level: str = "standard",
    ) -> dict:
        """
        Compute a freight quote dictionary for the given route, weight, and service level.

        Rules:
        1. Raise QuoteValidationError if weight_kg <= 0.
        2. Normalize service_level (strip + lower); raise QuoteValidationError
           if not 'standard' or 'express'.
        3. Find matching lane in self.rates_df (case-insensitive, trimmed origin & destination).
           Raise QuoteValidationError if no lane matches.
        4. Base freight = max(weight_kg * base_rate_per_kg, min_charge_inr).
           If service_level == 'express', multiply base freight by express_multiplier.
        5. Fuel surcharge = base freight * (fuel_surcharge_pct / 100).
        6. Return dict with native Python types:
           - origin_city (str)
           - destination_city (str)
           - weight_kg (float, rounded to 2 decimals)
           - service_level (str)
           - base_freight_inr (float, rounded to 2 decimals)
           - fuel_surcharge_inr (float, rounded to 2 decimals)
           - total_inr (float, rounded to 2 decimals)
        """
        
        if weight_kg <= 0:
            raise QuoteValidationError("Weight must be greater than zero.")

        service_level = service_level.strip().lower()
        if service_level not in ("standard", "express"):
            raise QuoteValidationError("Invalid service level.")

        
        origin_clean = origin.strip().lower()
        destination_clean = destination.strip().lower()

        lane = self.rates_df[
            (self.rates_df["origin_city"].str.strip().str.lower() == origin_clean)
            & (self.rates_df["destination_city"].str.strip().str.lower() == destination_clean)
        ]

        if lane.empty:
            raise QuoteValidationError(f"Unsupported route {origin} {destination}")

        rate = lane.iloc[0]

        

        
        base_rate = float(rate["base_rate_per_kg"])
        min_charge = float(rate["min_charge_inr"])
        express_multiplier = float(rate["express_multiplier"])
        fuel_surcharge_pct = float(rate["fuel_surcharge_pct"])

        base_freight = max(weight_kg * base_rate, min_charge)

        if service_level == "express":
            base_freight *= express_multiplier

        fuel_surcharge = base_freight * (fuel_surcharge_pct / 100)
        total = base_freight + fuel_surcharge

        return {
            "origin_city": str(rate["origin_city"]).strip(),
            "destination_city": str(rate["destination_city"]).strip(),
            "weight_kg": round(float(weight_kg), 2),
            "service_level": service_level,
            "base_freight_inr": round(base_freight, 2),
            "fuel_surcharge_inr": round(fuel_surcharge, 2),
            "total_inr": round(total, 2),
        }



def build_parser() -> argparse.ArgumentParser:
    """Build and return the CLI ArgumentParser for freight quote calculation."""
   
    parser = argparse.ArgumentParser(description="Calculate freight quotes")
    parser.add_argument("--origin", required=True)
    parser.add_argument("--destination", required=True)
    parser.add_argument("--weight", type=float, required=True)
    parser.add_argument("--service", default="standard")
    parser.add_argument("--rates", default="data/lane_rates.csv")
    parser.add_argument("--output")
    return parser

def main(argv: list[str] | None = None) -> int:
    """Parse CLI arguments, calculate quote, print JSON (and optionally save), return exit code."""
   
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        calculator = QuoteCalculator(args.rates)
        quote = calculator.calculate_quote(
            args.origin,
            args.destination,
            args.weight,
            args.service
        )

        quote_json = json.dumps(quote, indent=4)
        print(quote_json)

        if args.output:
            Path(args.output).write_text(quote_json, encoding="utf-8")

        return 0

    except (QuoteValidationError, FileNotFoundError) as exc:
        print(f"Error: {exc}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
