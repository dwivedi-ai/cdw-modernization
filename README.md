# Cloud Data Warehouse Modernization

A modern ETL pipeline built with Docker, PostgreSQL, Apache Airflow, and Python.

## Overview

This project demonstrates a complete data warehouse pipeline that ingests CSV sales data, cleans and transforms it using Python, loads it into PostgreSQL, and creates business intelligence tables.

## Architecture

```
CSV Files → Apache Airflow → PostgreSQL → Analytics Tables
```

## Project Structure

```
cdw_modernization/
├── docker-compose.yml          # Infrastructure setup
├── setup.sh                   # Quick start script
├── dags/
│   └── etl_sales_pipeline.py   # ETL workflow
├── sql/
│   ├── create_raw_tables.sql   # Raw data schema
│   └── create_curated_tables.sql # Clean data schema
├── data/
│   └── sales_data.csv          # Sample dataset (30 records)
├── notebooks/
│   └── data_cleaning_demo.ipynb # Analysis notebook
└── dashboards/
    └── *.csv files             # Exported data for BI tools
```

## Quick Start

### 1. Start Services
```bash
git clone <this-repo>
cd cdw_modernization
./setup.sh
```

### 2. Run ETL Pipeline
1. Go to http://localhost:8080 (admin/admin)
2. Find `etl_sales_pipeline` DAG
3. Toggle it ON and click "Trigger DAG"
4. Watch all 3 tasks complete successfully

### 3. View Results
- **Airflow UI**: http://localhost:8080
- **Database**: http://localhost:8081 (server: postgres, user: airflow, password: airflow)
- **Exported Data**: Check `/dashboards/` folder for CSV files

## ETL Pipeline Results

- **Input**: 30 raw sales records
- **Output**: 29 clean records (96.7% data quality)
- **Regional Analysis**: 4 markets processed
- **Product Analytics**: 6 categories analyzed
- **Total Revenue**: $16,848.67 processed

## Data Outputs

### Database Tables
- `raw.sales` - Original CSV data
- `curated.sales` - Cleaned transaction records
- `curated.sales_by_region` - Regional summaries
- `curated.sales_by_product` - Product analytics

### CSV Exports (for BI Tools)
- `dashboards/sales_data.csv` - Individual transactions
- `dashboards/sales_by_region.csv` - Regional summaries  
- `dashboards/sales_by_product.csv` - Product analytics

## Business Intelligence

Import the CSV files from `/dashboards/` into Tableau Public or other BI tools.

## Stop Services
```bash
docker compose down -v
```

## Technologies
- **Docker** - Containerization
- **PostgreSQL** - Data warehouse
- **Apache Airflow** - Workflow orchestration
- **Python/Pandas** - Data processing
- **Adminer** - Database management
