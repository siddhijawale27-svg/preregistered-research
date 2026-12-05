"""Minimal, deterministic data pipeline with explicit output contract."""
from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {"participant_id", "group", "outcome"}
OUTPUT_COLUMNS = ["participant_id", "group", "outcome", "outcome_centered"]


def transform(input_path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(input_path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    # Example validation only. Replace with preregistered study-specific rules.
    df = df.loc[:, ["participant_id", "group", "outcome"]].copy()
    df["outcome"] = pd.to_numeric(df["outcome"], errors="coerce")
    df = df.dropna(subset=["participant_id", "group", "outcome"])
    df = df.drop_duplicates(subset=["participant_id"], keep="first")
    if df.empty:
        raise ValueError("No valid observations remain after validation.")

    df["outcome_centered"] = df["outcome"] - df["outcome"].mean()
    return df[OUTPUT_COLUMNS].reset_index(drop=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    result = transform(args.input)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output, index=False)
    print(f"Wrote {len(result)} rows to {output}")


if __name__ == "__main__":
    main()
