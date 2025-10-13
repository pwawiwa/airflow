import os
import requests
import json
from datetime import datetime

def extract_data():
    """
    Fetch data from the FakeStore API and store it as raw JSON.
    """
    url = "https://fakestoreapi.com/products"
    response = requests.get(url)
    response.raise_for_status()  # raise error if failed

    data = response.json()

    # Define raw data path
    raw_dir = "/opt/airflow/data/raw"
    os.makedirs(raw_dir, exist_ok=True)

    # Filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(raw_dir, f"products_{timestamp}.json")

    # Save the JSON data
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

    print(f"✅ Data extracted successfully: {file_path}")
    return file_path