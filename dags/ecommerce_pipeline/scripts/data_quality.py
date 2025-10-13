from sqlalchemy import create_engine, text

def data_quality_checks():
    user = "airflow"
    password = "airflow"
    host = "postgres"
    port = "5432"
    database = "airflow"

    engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{database}")

    checks = {
        "Table not empty": "SELECT COUNT(*) FROM products_cleaned;",
        "No null prices": "SELECT COUNT(*) FROM products_cleaned WHERE price IS NULL;",
        "No null categories": "SELECT COUNT(*) FROM products_cleaned WHERE category IS NULL;"
    }

    with engine.connect() as conn:
        for desc, query in checks.items():
            result = conn.execute(text(query)).scalar()
            if desc == "Table not empty" and result == 0:
                raise ValueError("❌ Data quality check failed: products_cleaned table is empty!")
            if desc != "Table not empty" and result > 0:
                raise ValueError(f"❌ Data quality check failed: {result} {desc.lower()}")
            print(f"✅ Passed: {desc}")