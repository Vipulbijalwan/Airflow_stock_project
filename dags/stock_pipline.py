import sys
import os


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from airflow.sdk import dag, task
from datetime import datetime


from scripts.extracting_data import extracting_data
from scripts.raw_data_store import transform_to_silver
from scripts.gold_layer import transform_to_gold



@dag(
    dag_id="stock_ops_medallion_pipeline",
    start_date=datetime(2026, 4, 10),   
    schedule="*/5 * * * *",            
    catchup=False,
    tags=["stock_pipeline"]
)
def stock_ops_medallion_pipeline():

    @task
    def extract():
        return extracting_data()

    @task
    def silver(bronze_path):
        return transform_to_silver(bronze_path)

    @task
    def gold(silver_path):
        return transform_to_gold(silver_path)

    
    bronze = extract()
    silver_out = silver(bronze)
    gold(silver_out)


# ✅ Instantiate DAG
stock_ops_medallion_pipeline()