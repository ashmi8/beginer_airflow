from airflow import DAG
from airflow.decorators import task
from datetime import datetime

## Define the DAG
with DAG(
    dag_id='math_sequence_dag_with_taskflow',
    start_date=datetime(2025, 12, 17),
    schedule='@once',
    catchup=False
) as dag:

    #Task 1 : Start with initial number
    @task
    def start_number():
        initial_value = 10
        print(f"Starting with number {initial_value}")
        return initial_value
    
    #Task 2 : Add 5 to the number
    @task
    def add_five(number):
        new_value = number + 5
        print(f"Add 5: {number} + 5 = {new_value}")
        return new_value
    
    #Task 3 : Multiply the result by 2
    @task
    def multiply_by_two(number):
        new_value = number * 2
        print(f"Multiply by 2: {number} * 2 = {new_value}")
        return new_value
    
    #Task 4 : Subtract 3 from the result
    @task
    def subtract_three(number):
        new_value = number - 3
        print(f"Subtract 3: {number} - 3 = {new_value}")
        return new_value    
    
    #Task 5 : Calculate the square of the result
    @task
    def square_result(number):
        new_value = number ** 2
        print(f"Square the result: {number}^2 = {new_value}")
        return new_value
    
    # Define the task dependencies 
    initial_number = start_number()
    after_addition = add_five(initial_number)
    after_multiplication = multiply_by_two(after_addition)
    after_subtraction = subtract_three(after_multiplication)
    final_result = square_result(after_subtraction)
