import os
import pandas as pd
from sqlalchemy import create_engine

def load_to_db():
    processed_dir = "/opt/airflow/data/processed"
    csv_files = sorted(
        [f for f in os.listdir(processed_dir) if f.endswith(".csv")],
        key=lambda f: os.path.getmtime(os.path.join(processed_dir, f)),
        reverse=True
    )

    if not csv_files:
        raise FileNotFoundError("No processed CSV files found in /opt/airflow/data/processed/")

    latest_csv = os.path.join(processed_dir, csv_files[0])
    print(f"📥 Loading file: {latest_csv}")

    df = pd.read_csv(latest_csv)

    # connection to PostgreSQL
    user = "airflow"
    password = "airflow"
    host = "postgres"
    port = "5432"
    database = "airflow"

    engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{database}")

    # load into table
    table_name = "products_cleaned"
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    print(f"✅ Data loaded successfully into table '{table_name}'")