# Bootcamp Progress Tracker

- **Current Phase:** Phase 2 — Clean Python Modules, Helper Functions & `pytest`
- **Current Exercise:** Exercise 2.1 — Freight Invoice Validator & Billing Module (`src/billing_helpers.py`, `src/invoice_report.py`)
- **Status:** Completed (2026-12-19)

## Completed
- Repository initialized with Phase 1 Exercise 1.1 scaffolding.
- **2026-12-16:** Completed Exercise 1.1 (`src/shipment_summary.py`) — all 8 micro-steps implemented, `pytest` passing (2/2 tests).
- **2026-12-19:** Completed Exercise 2.1 (`src/billing_helpers.py`, `src/invoice_report.py`) — all 9 micro-steps implemented, `pytest` passing (6/6 tests total).

## Concepts Learned
- Loading CSVs into pandas with `pd.read_csv()`
- Vectorized string cleaning (`.str.strip().str.lower()`) and boolean row filtering (`df = df[...]`)
- Removing missing dates/fields with `df.dropna(subset=[...])`
- Parsing date strings with `pd.to_datetime()` and computing integer day differences via `.dt.days`
- Aggregating columns (`.sum()`, `.mean()`, `.tolist()`) and grouping rows with `df.groupby()`
- Saving formatted JSON with `with open(..., "w", encoding="utf-8")` and `json.dump(..., indent=2)`
- Writing reusable pure Python helpers (`normalize_text`, `calculate_line_total`) and importing across modules (`from src.billing_helpers import ...`)
- Guarding against `None` with `if value is None:` and failing fast with `raise ValueError(...)` (vs. `return`)
- Applying helpers to pandas columns (`df["col"].apply(func)`) and row-by-row (`df.apply(lambda row: ..., axis=1)`)
- Finding max records using `.idxmax()` + `.loc[row_label, col_name]`

## Shaky (Revisit in Future Exercises)
- Parentheses nesting when wrapping `round(float(...), 2)`
- Why pandas/NumPy numbers (`int64`, `float64`) must be cast to native Python `int()` / `float()` before `json.dump()` (practiced well in Exercise 2.1; keep reinforcing)
- Remembering empty-table guards (`if df.empty:`) before `.idxmax()` and cleaning up leftover `# TODO` comments

## Next Step
- Type `start` next session to generate **Phase 3 — Exercise 3.1: Freight Quote Calculator CLI** (classes, validation, exceptions, and `argparse`) and begin **Micro-Step 1**.
