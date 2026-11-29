"""Summarize preliminary ground mass without silently treating unknowns as zero."""
import csv
from pathlib import Path


def summarize(path):
    known, missing = 0.0, []
    with Path(path).open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if not row["unit_mass_g"].strip():
                missing.append(row["item"])
                continue
            quantity, mass = float(row["quantity"]), float(row["unit_mass_g"])
            if quantity <= 0 or mass < 0:
                raise ValueError(f"Invalid quantity or mass: {row['item']}")
            known += quantity * mass
    return known, missing


if __name__ == "__main__":
    subtotal, missing = summarize(Path(__file__).with_name("mass_budget.csv"))
    print(f"Known subtotal: {subtotal:.1f} g")
    if missing:
        print("Incomplete mass budget — missing:")
        for item in missing:
            print(f"  - {item}")
    else:
        print("Complete entered budget (not necessarily measured mass).")
