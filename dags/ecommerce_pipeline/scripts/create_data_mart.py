from sqlalchemy import create_engine, text

def create_data_mart():
    user = "airflow"
    password = "airflow"
    host = "postgres"
    port = "5432"
    database = "airflow"

    engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{database}")

    with engine.begin() as conn:
        with open("/opt/airflow/dags/ecommerce_pipeline/sql/create_data_mart.sql", "r") as f:
            query = f.read()
        conn.execute(text(query))
        print("✅ Data Mart created: product_category_mart")