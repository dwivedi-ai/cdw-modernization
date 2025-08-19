<img width="1920" height="1080" alt="Screenshot from 2025-08-19 11-57-54" src="https://github.com/user-attachments/assets/caef4c60-dc2d-461e-b2a8-a77d008c0d07" /># Cloud Data Warehouse Modernization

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

## Screenshots from the Output

<img width="1920" height="1080" alt="Screenshot from 2025-08-19 11-57-43" src="https://github.com/user-attachments/assets/32638386-1600-43cd-aaf6-c00cbf34f052" />
<img width="1920" height="1080" alt="Screenshot from 2025-08-19 11-57-54" src="https://github.com/user-attachments/assets/a1e71e38-7117-4bd4-a2a3-6aff6eef803e" />
<img width="1920" height="1080" alt="Screenshot from 2025-08-19 11-58-17" src="https://github.com/user-attachments/assets/3b4dabf1-9932-49f5-8615-801a6c861e2e" />
<img width="1920" height="1080" alt="Screenshot from 2025-08-19 12-03-27" src="https://github.com/user-attachments/assets/7a00cf49-f0c2-4001-be79-10d16ca46bd4" />
<img width="1920" height="1080" alt="Screenshot from 2025-08-19 12-03-37" src="https://github.com/user-attachments/assets/0fe3585d-9253-4b3a-9762-d515ccbdec16" />
<img width="1920" height="1080" alt="Screenshot from 2025-08-19 12-03-47" src="https://github.com/user-attachments/assets/58a8c301-83f3-4678-ad98-1d9159a20f95" />

## Dashboards

<img width="1068" height="794" alt="Screenshot 2025-08-19 135450" src="https://github.com/user-attachments/assets/ffd323a1-7421-4709-b03f-a143991007c6" />
<img width="1060" height="788" alt="Screenshot 2025-08-19 135503" src="https://github.com/user-attachments/assets/4ae78fda-d2b4-469c-9344-7f4adc28f532" />
<img width="1067" height="778" alt="Screenshot 2025-08-19 135514" src="https://github.com/user-attachments/assets/b0449eab-fb30-42c3-b919-c77ae883a775" />

