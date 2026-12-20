import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def generate_credit_data(rows: int, seed: int, drift: bool = False) -> pd.DataFrame:

    #* Create a reproducible random number generator using the given seed
    rng = np.random.default_rng(seed)

    #* Generate random realistic features for each customer
    income = rng.integers(20000, 110000, size=rows)          #* Annual/monthly income between 20k and 110k
    credit_score = rng.integers(520, 830, size=rows)         #* Credit score between 520 and 830
    existing_loans = rng.integers(0, 6, size=rows)           #* Number of active loans between 0 and 5
    noise = rng.normal(0, 0.35, size=rows)                   #* Small random noise so data isn't 100% rigid

    if not drift:
        #* Normal economy rule: lower credit score + more loans + lower income = higher default risk
        risk_score = (
            (660 - credit_score) / 60.0
            + (existing_loans - 1.5) * 0.55
            + (50000 - income) / 30000.0
            + noise
        )
    else:
        #* Drifted economy rule: existing loans & lower income hurt much more than before
        risk_score = (
            (620 - credit_score) / 80.0
            + (existing_loans - 0.8) * 1.15
            + (65000 - income) / 22000.0
            + noise
        )

    #* Convert continuous risk score into binary target (1 = Defaulter, 0 = Safe)
    will_default = (risk_score > 0.45).astype(int)

    #* Combine features and target into a clean Pandas table
    return pd.DataFrame(
        {
            "income": income,
            "credit_score": credit_score,
            "existing_loans": existing_loans,
            "will_default": will_default,
        }
    )


def main() -> None:

    #* Read command-line flags (--rows, --seed, --drift, --output)
    parser = argparse.ArgumentParser(description="Generate synthetic credit risk batch data.")
    parser.add_argument("--rows", type=int, default=1600, help="Number of rows to generate")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument("--drift", action="store_true", help="Simulate data distribution drift")
    parser.add_argument("--output", type=Path, required=True, help="Output CSV path")
    args = parser.parse_args()

    #* Create output folder if missing and save generated dataset as CSV
    args.output.parent.mkdir(parents=True, exist_ok=True)
    df = generate_credit_data(rows=args.rows, seed=args.seed, drift=args.drift)
    df.to_csv(args.output, index=False)

    #* Print summary so we can verify row count and defaulter percentage in logs
    default_rate = df["will_default"].mean() * 100
    print(f"Generated {len(df)} rows -> {args.output} (seed={args.seed}, drift={args.drift}, default_rate={default_rate:.1f}%)")


if __name__ == "__main__":
    main()
