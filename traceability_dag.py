import pathlib, sys
from datetime import datetime, timedelta
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

PROJECT = pathlib.Path.home() / "phase3"

with DAG("sdi_traceability_pipeline", start_date=datetime(2026, 1, 1), schedule=timedelta(minutes=2),
         catchup=False, max_active_runs=1,
         default_args={"retries": 1, "retry_delay": timedelta(seconds=30)}) as dag:
    load = BashOperator(task_id="load_and_validate", bash_command=f"{sys.executable} {PROJECT}/pipeline.py load")
    publish = BashOperator(task_id="publish_to_postgres", bash_command=f"{sys.executable} {PROJECT}/pipeline.py publish")
    load >> publish
