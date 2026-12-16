# Bootcamp Progress Tracker

- **Current Phase:** Phase 1 — Warm-up with Pandas & Clean Python Modules
- **Current Exercise:** Exercise 1.1 — Shipment Delay & Transit Summary (`src/shipment_summary.py`)
- **Status:** Completed (2026-12-16)

## Completed
- Repository initialized with Phase 1 Exercise 1.1 scaffolding.
- **2026-12-16:** Completed Exercise 1.1 (`src/shipment_summary.py`) — all 8 micro-steps implemented, `pytest` passing (2/2 tests).

## Concepts Learned
- Loading CSVs into pandas with `pd.read_csv()`
- Vectorized string cleaning (`.str.strip().str.lower()`) and boolean row filtering (`df = df[...]`)
- Removing missing dates with `df.dropna(subset=[...])`
- Parsing date strings with `pd.to_datetime()` and computing integer day differences via `.dt.days`
- Aggregating columns (`.sum()`, `.mean()`, `.tolist()`) and grouping rows with `df.groupby()`
- Saving formatted JSON with `with open(..., "w", encoding="utf-8")` and `json.dump(..., indent=2)`

## Shaky (Revisit in Future Exercises)
- Why pandas/NumPy numbers (`int64`, `float64`) must be cast to native Python `int()` / `float()` before `json.dump()`
- Distinction between `pd.to_datetime()` (text → date objects) and `.dt.days` (timedelta → `int`)
- Small syntax muscle memory: assigning filtered DataFrames back (`df = df[...]`), `=` in keyword arguments (`subset=[...]`), and commas between dict items

## Next Step
- Type `start` next session to generate **Phase 2 — Exercise 2.1** (clean Python modules, helper functions, and `pytest` edge cases) and begin **Micro-Step 1**.
