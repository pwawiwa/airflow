from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from ecommerce_pipeline.scripts.extract_data import extract_data
from ecommerce_pipeline.scripts.transform_data import transform_data
from ecommerce_pipeline.scripts.load_to_db import load_to_db
from ecommerce_pipeline.scripts.create_data_mart import create_data_mart
from ecommerce_pipeline.scripts.data_quality import data_quality_checks
from ecommerce_pipeline.scripts.slack_notifier import notify_slack
# default arguments for all tasks
default_args = {
    'owner': 'tomo',
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
    'on_failure_callback': notify_slack,  # sends Slack message when task fails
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
        print("Starting the E-Commerce Data Pipeline")

    start_task = PythonOperator(
        task_id='start_message',
        python_callable=start_message
    )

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

    data_mart_task = PythonOperator(
        task_id='create_data_mart',
        python_callable=create_data_mart,
    )

    data_quality_task = PythonOperator(
        task_id='data_quality_checks',
        python_callable=data_quality_checks,
    )

    
    start_task >> extract_task >> transform_task >> load_task >> data_mart_task >> data_quality_task