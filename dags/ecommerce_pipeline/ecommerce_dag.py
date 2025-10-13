from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from ecommerce_pipeline.scripts.extract_data import extract_data
from ecommerce_pipeline.scripts.transform_data import transform_data
from ecommerce_pipeline.scripts.load_to_db import load_to_db


extract_task = PythonOperator(
    task_id='extract_data',
    python_callable=extract_data,
)

transform_task = PythonOperator(
    task_id='transform_data',
    python_callable=transform_data,
)

load_task = PythonOperator(
    task_id='load_to_db',
    python_callable=load_to_db,
)

# default arguments for all tasks
default_args = {
    'owner': 'tomo',
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

# DAG definition
with DAG(
    dag_id='ecommerce_data_pipeline',
    default_args=default_args,
    description='ETL pipeline for e-commerce analytics',
    start_date=datetime(2025, 10, 1),
    schedule='@daily',
    catchup=False,
    tags=['ecommerce'],
) as dag:

    def start_message():
        print("Starting the E-Commerce Data Pipeline!")

    start_task = PythonOperator(
        task_id='start_message',
        python_callable=start_message
    )

    start_task >> extract_task >> transform_task >> load_task