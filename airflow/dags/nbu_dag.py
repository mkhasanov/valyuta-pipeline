from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import requests
import psycopg2
from datetime import datetime as dt

def fetch_and_save():
    response = requests.get('https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/')
    data = response.json()

    kurs = data[0]['Rate']
    ozgarish = data[0]["Diff"]

    sana = dt.strptime(data[0]["Date"], "%d.%m.%Y").strftime("%Y-%m-%d")

    with psycopg2.connect(
        host="host.docker.internal",
        port=5432,
        database="postgres",
        user="postgres",
        password="Mahmudiy0620."
    ) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO valyuta_kurs (sana, kurs, ozgarish) VALUES (%s, %s, %s)",
            (sana, kurs, ozgarish)
        )
        conn.commit()


with DAG(
    dag_id='nbu_kurs',
    start_date=datetime(2026,1,1),
    schedule='@daily',
    catchup=False,
) as dag:
    task = PythonOperator(
        task_id="fetch_nbu",
        python_callable=fetch_and_save,
    )

