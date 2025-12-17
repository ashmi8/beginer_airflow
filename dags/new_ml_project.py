from airflow import DAG 
from airflow.operators.python import PythonOperator
from datetime import datetime

## Define our task 1
def preprocess_data():
    print("Preprocessing data...")

## Define our task 2
def train_model():
    print("Training model...")

## Define our task 3
def evaluate_model():
    print("Evaluating model...")

## Define the DAG
with DAG(
    'new_ml_project',
    start_date=datetime(2025, 12, 17),
    schedule='@weekly'
) as dag:

    # Define the tasks
    task1 = PythonOperator(
        task_id='preprocess_data',
        python_callable=preprocess_data
    )

    task2 = PythonOperator(
        task_id='train_model',
        python_callable=train_model
    )

    task3 = PythonOperator(
        task_id='evaluate_model',
        python_callable=evaluate_model
    )

    ## Set task dependencies
    task1 >> task2 >> task3