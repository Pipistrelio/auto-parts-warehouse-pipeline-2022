from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from scripts.extract_inventory_api import extract_inventory
from scripts.transform_stock_data import transform_inventory
from scripts.load_to_postgres import load_inventory
from scripts.reconcile_reports import generate_report

default_args = {
    "owner": "data_team",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=10),
}

with DAG(
    dag_id="warehouse_sync_dag",
    default_args=default_args,
    schedule_interval="@daily",
    start_date=datetime(2022, 3, 1),
    catchup=False,
    tags=["inventory", "sync"],
) as dag:

    extract = PythonOperator(
        task_id="extract_inventory",
        python_callable=extract_inventory,
    )

    transform = PythonOperator(
        task_id="transform_inventory",
        python_callable=transform_inventory,
    )

    load = PythonOperator(
        task_id="load_inventory",
        python_callable=load_inventory,
    )

    report = PythonOperator(
        task_id="generate_report",
        python_callable=generate_report,
    )

    extract >> transform >> load >> report
