
import os

import requests
from datetime import date, datetime
import json
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

def extracting_data():

    API_KEY = os.getenv("FINNHUB_API_KEY")
    BASE_URL = "https://finnhub.io/api/v1/quote"

    SYMBOLS = ["AAPL", "MSFT", "TSLA", "GOOGL", "AMZN"]

    now = datetime.now()

    bronze_path = Path(f"./data_lake/bronze/stocks/{now.year}/{now.month}/{now.day}")
    bronze_path.mkdir(parents=True, exist_ok=True)

  # ✅ One file per day
    file_path = bronze_path / "stock_data.json"
   

# ✅ Load existing data
    if file_path.exists():
        try:
            with open(file_path, "r") as f:
                existing_data = json.load(f)
        except:
            existing_data = []
    else:
        existing_data = []

    new_data = []

    for symbol in SYMBOLS:
        params = {
            "symbol": symbol,
            "token": API_KEY
        }

        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()  
        data = response.json()

        result = {
            "symbol": symbol,
            "date": str(date.today()),
            "data": data
        }

        new_data.append(result)

    existing_data.append(new_data)

    # ✅ Save file
    with open(file_path, "w") as f:
        json.dump(existing_data, f, indent=2)

    print(f"Saved to Bronze: {file_path}")

    return str(file_path)   