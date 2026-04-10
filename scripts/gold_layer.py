import pandas as pd
from pathlib import Path

def transform_to_gold(silver_file_path):

    df = pd.read_csv(silver_file_path)

    # ✅ Recreate timestamp
    df["timestamp"] = pd.to_datetime(
        df["date"].astype(str) + " " +
        df["hour"].astype(str) + ":" +
        df["minute"].astype(str),
        errors="coerce"
    )

    # ✅ Ensure proper date
    df["date"] = pd.to_datetime(df["date"]).dt.date

    # 🚀 IMPORTANT: Process EACH DATE separately
    for date, group in df.groupby("date"):

        gold_df = group.groupby(["symbol", "date"]).agg({
            "current_price": "mean",
            "high": "max",
            "low": "min",
            "open": "mean",
            "prev_close": "mean"
        }).reset_index()

        # ✅ Rename
        gold_df = gold_df.rename(columns={
            "current_price": "avg_price",
            "high": "max_price",
            "low": "min_price"
        })

        # ✅ Path per date
        gold_path = Path(f"./data_lake/gold/{date}/daily_gold.csv")
        gold_path.parent.mkdir(parents=True, exist_ok=True)

        # ✅ Overwrite per date (correct)
        gold_df.to_csv(gold_path, index=False)

        print(f"Saved to Gold: {gold_path}")

    return "Gold transformation complete"