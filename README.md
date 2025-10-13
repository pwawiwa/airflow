E-Commerce Data Pipeline (Apache Airflow + PostgreSQL)

This repository contains a complete data pipeline built using Apache Airflow, Python, and PostgreSQL.
The project simulates a real-world data engineering workflow for processing e-commerce product data — starting from API extraction to data warehousing and monitoring.

⸻

Overview

The main purpose of this project is to automate and standardize how raw product data is collected, cleaned, stored, and made available for analytics.
It was developed as a practical exercise in applying Airflow concepts such as task orchestration, data dependency management, and modular pipeline design.

Pipeline Flow
	1.	Extract,Fetch product data from the FakeStore API.
	2.	Transform, Clean and normalize the dataset using Pandas (handling missing values, data types, and structure).
	3.	Load, Insert the cleaned data into PostgreSQL.
	4.	Data Mart, Aggregate key metrics (average, min, max price per category).
	5.	Data Quality Checks, Ensure table integrity (no nulls, non-empty data).
	6.	Notification, Send alerts to Slack or email on pipeline success/failure.

⸻

Architecture

           +------------------+
           |  FakeStore API   |
           +---------+--------+
                     |
                [Extract]
                     |
                [Transform]
                     |
                [Load → PostgreSQL]
                     |
                [Create Data Mart]
                     |
                [Data Quality Checks]
                     |
                [Slack / Email Alerts]


⸻

Stack

Component	Technology
Orchestration	Apache Airflow 3.1
Language	Python 3.12
Storage	PostgreSQL
Transformation	Pandas
Messaging	Slack Webhook / SMTP
Containerization	Docker Compose


⸻

Project Structure

airflow/
├── dags/
│   └── ecommerce_pipeline/
│       ├── ecommerce_dag.py
│       ├── scripts/
│       │   ├── extract_data.py
│       │   ├── transform_data.py
│       │   ├── load_to_db.py
│       │   ├── create_data_mart.py
│       │   ├── data_quality.py
│       │   └── slack_notifier.py
│       └── sql/
│           └── create_data_mart.sql
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docker-compose.yml
└── README.md


⸻

How to Run

1. Start Airflow

docker compose up -d

2. Access the Airflow Web UI

Visit http://localhost:8080 and log in with your configured credentials.

3. Trigger the DAG

From the UI or directly via CLI:

docker exec -it bismillahairflow-airflow-apiserver-1 bash
airflow dags trigger ecommerce_data_pipeline

4. Inspect Output
	•	Raw data stored under /opt/airflow/data/raw/
	•	Processed data under /opt/airflow/data/processed/
	•	Data mart created as a PostgreSQL table: product_category_mart

⸻

Optional: Visualization with Metabase

You can use Metabase to explore your data mart.

docker run -d -p 3000:3000 --name metabase metabase/metabase

Then connect it to your PostgreSQL instance:

Host: postgres
Port: 5432
Database: airflow
Username: airflow
Password: airflow

Example visualizations:
	•	Product count by category
	•	Average price by category
	•	Price distribution across products

⸻

Mantap.
