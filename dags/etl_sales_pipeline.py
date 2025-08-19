from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.postgres.operators.postgres import PostgresOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook
import pandas as pd
import logging

default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

dag = DAG(
    'etl_sales_pipeline',
    default_args=default_args,
    description='Sales Data ETL Pipeline',
    schedule_interval=timedelta(days=1),
    catchup=False
)

def load_csv_to_postgres():
    """Load CSV data into raw sales table"""
    logging.info("Starting CSV to Postgres load")
    
    # Read CSV file
    df = pd.read_csv('/opt/airflow/data/sales_data.csv')
    logging.info(f"Loaded {len(df)} rows from CSV")
    
    # Connect to Postgres
    postgres_hook = PostgresHook(postgres_conn_id='postgres_default')
    engine = postgres_hook.get_sqlalchemy_engine()
    
    # Clear existing data
    postgres_hook.run("TRUNCATE TABLE raw.sales")
    
    # Load data
    df.to_sql('sales', engine, schema='raw', if_exists='append', index=False)
    logging.info("CSV data loaded to raw.sales table")

def clean_and_transform_data():
    """Clean raw data and load into curated table"""
    logging.info("Starting data cleaning and transformation")
    
    postgres_hook = PostgresHook(postgres_conn_id='postgres_default')
    
    # Get raw data
    df = pd.read_sql("SELECT * FROM raw.sales", postgres_hook.get_sqlalchemy_engine())
    logging.info(f"Retrieved {len(df)} rows from raw.sales")
    
    # Data cleaning
    # Remove rows with missing order_id
    df = df.dropna(subset=['order_id'])
    
    # Fill missing regions with 'Unknown'
    df['region'] = df['region'].fillna('Unknown')
    
    # Fill missing products with 'Unknown Product'
    df['product'] = df['product'].fillna('Unknown Product')
    
    # Remove rows with missing order_date
    df = df.dropna(subset=['order_date'])
    
    # Convert order_date to proper date format
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    # Fill missing quantities with 1
    df['quantity'] = df['quantity'].fillna(1)
    
    # Calculate total_sales if missing
    df['total_sales'] = df.apply(
        lambda row: row['quantity'] * row['unit_price'] if pd.isna(row['total_sales']) else row['total_sales'],
        axis=1
    )
    
    logging.info(f"Cleaned data: {len(df)} rows remaining")
    
    # Clear existing curated data
    postgres_hook.run("TRUNCATE TABLE curated.sales")
    
    # Load cleaned data
    engine = postgres_hook.get_sqlalchemy_engine()
    df.to_sql('sales', engine, schema='curated', if_exists='append', index=False)
    logging.info("Cleaned data loaded to curated.sales table")

def create_aggregations():
    """Create aggregated tables for reporting"""
    logging.info("Creating aggregations")
    
    postgres_hook = PostgresHook(postgres_conn_id='postgres_default')
    
    # Sales by region
    region_sql = """
    INSERT INTO curated.sales_by_region (region, total_orders, total_quantity, total_revenue, avg_order_value, report_date)
    SELECT 
        region,
        COUNT(*) as total_orders,
        SUM(quantity) as total_quantity,
        SUM(total_sales) as total_revenue,
        AVG(total_sales) as avg_order_value,
        CURRENT_DATE as report_date
    FROM curated.sales
    GROUP BY region
    ON CONFLICT (region, report_date) 
    DO UPDATE SET
        total_orders = EXCLUDED.total_orders,
        total_quantity = EXCLUDED.total_quantity,
        total_revenue = EXCLUDED.total_revenue,
        avg_order_value = EXCLUDED.avg_order_value;
    """
    
    # Sales by product
    product_sql = """
    INSERT INTO curated.sales_by_product (product, total_orders, total_quantity, total_revenue, avg_unit_price, report_date)
    SELECT 
        product,
        COUNT(*) as total_orders,
        SUM(quantity) as total_quantity,
        SUM(total_sales) as total_revenue,
        AVG(unit_price) as avg_unit_price,
        CURRENT_DATE as report_date
    FROM curated.sales
    GROUP BY product
    ON CONFLICT (product, report_date) 
    DO UPDATE SET
        total_orders = EXCLUDED.total_orders,
        total_quantity = EXCLUDED.total_quantity,
        total_revenue = EXCLUDED.total_revenue,
        avg_unit_price = EXCLUDED.avg_unit_price;
    """
    
    postgres_hook.run("DELETE FROM curated.sales_by_region WHERE report_date = CURRENT_DATE")
    postgres_hook.run("DELETE FROM curated.sales_by_product WHERE report_date = CURRENT_DATE")
    
    postgres_hook.run(region_sql)
    postgres_hook.run(product_sql)
    
    logging.info("Aggregations completed")

# Task definitions
load_csv_task = PythonOperator(
    task_id='load_csv_to_postgres',
    python_callable=load_csv_to_postgres,
    dag=dag
)

clean_transform_task = PythonOperator(
    task_id='clean_and_transform_data',
    python_callable=clean_and_transform_data,
    dag=dag
)

create_aggregations_task = PythonOperator(
    task_id='create_aggregations',
    python_callable=create_aggregations,
    dag=dag
)

# Task dependencies
load_csv_task >> clean_transform_task >> create_aggregations_task
