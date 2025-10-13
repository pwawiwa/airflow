import os
import json
import pandas as pd
from datetime import datetime

def transform_data():
    raw_dir = "/opt/airflow/data/raw"
    processed_dir = "/opt/airflow/data/processed"
    os.makedirs(processed_dir, exist_ok=True)

    # find the latest raw JSON file
    json_files = sorted(
        [f for f in os.listdir(raw_dir) if f.endswith(".json")],
        key=lambda f: os.path.getmtime(os.path.join(raw_dir, f)),
        reverse=True
    )

    if not json_files:
        raise FileNotFoundError("No raw JSON files found in /opt/airflow/data/raw/")

    latest_file = os.path.join(raw_dir, json_files[0])
    print(f"📦 Using latest raw file: {latest_file}")

    # read and normalize JSON
    with open(latest_file, "r") as f:
        data = json.load(f)

    df = pd.json_normalize(data)

    # clean up column names
    df.columns = [c.replace('.', '_').lower() for c in df.columns]

    # drop duplicates, fill missing values
    df.drop_duplicates(inplace=True)
    df.fillna({'category': 'unknown', 'price': 0}, inplace=True)

    # create processed filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    processed_file = os.path.join(processed_dir, f"products_cleaned_{timestamp}.csv")

    df.to_csv(processed_file, index=False)
    print(f"✅ Cleaned data saved to: {processed_file}")
    return processed_file