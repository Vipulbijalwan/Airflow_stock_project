import pandas as pd
import json
from pathlib import Path

def transform_to_silver(bronze_file_path):

    # ✅ Load JSON
    with open(bronze_file_path) as f:
        raw_data = json.load(f)

    # 🚀 Step 1: Flatten outer list
    data = raw_data[0]   # IMPORTANT FIX

    # 🚀 Step 2: Normalize nested JSON
    df = pd.json_normalize(data)

    print("Columns:", df.columns)

    # ✅ Rename columns
    df = df.rename(columns={
        "data.c": "current_price",
        "data.h": "high",
        "data.l": "low",
        "data.o": "open",
        "data.pc": "prev_close",
        "data.t": "timestamp"
    })

    # ✅ Convert timestamp (Unix → datetime)
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="s", errors="coerce")

    # ✅ Feature engineering
    df["date"] = df["timestamp"].dt.date
    df["hour"] = df["timestamp"].dt.hour
    df["minute"] = df["timestamp"].dt.minute

    # ✅ Select columns
    df = df[
        [
            "symbol",
            "date",
            "hour",
            "minute",
            "current_price",
            "high",
            "low",
            "open",
            "prev_close"
        ]
    ]

    df = df.fillna(0)

    # ✅ Path handling
    bronze_path = Path(bronze_file_path)
    silver_path = Path(str(bronze_path).replace("bronze", "silver"))
    silver_path.parent.mkdir(parents=True, exist_ok=True)

    silver_file = silver_path.with_suffix(".csv")

    # ✅ Append mode
    if silver_file.exists():
        df.to_csv(silver_file, mode="a", header=False, index=False)
    else:
        df.to_csv(silver_file, index=False)

    print(f"Saved to Silver: {silver_file}")

    return str(silver_file)