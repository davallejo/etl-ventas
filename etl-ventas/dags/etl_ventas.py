import os, sys
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

SCRIPTS_PATH = os.path.join(os.environ.get('AIRFLOW_HOME', '/opt/airflow'), 'scripts')
if SCRIPTS_PATH not in sys.path:
    sys.path.insert(0, SCRIPTS_PATH)

from extract_postgres import extract_postgres
from extract_mongo import extract_mongo
from transform_spark import transform

with DAG("etl_ventas", start_date=datetime(2025,9,1), schedule_interval=None, catchup=False) as dag:
    t1 = PythonOperator(task_id="extract_postgres", python_callable=extract_postgres)
    t2 = PythonOperator(task_id="extract_mongo", python_callable=extract_mongo)
    t3 = PythonOperator(task_id="transform", python_callable=transform)

    [t1, t2] >> t3
