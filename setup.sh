#!/bin/bash

# Quick setup for Cloud Data Warehouse Modernization

echo "🚀 Starting Cloud Data Warehouse..."

# Start services
docker compose up -d

echo "⏳ Waiting 30 seconds for services to initialize..."
sleep 30

echo "✅ Services started!"
echo ""
echo "Access your tools:"
echo "  Airflow UI: http://localhost:8080 (admin/admin)"
echo "  Database: http://localhost:8081"
echo ""
echo "Next: Enable and run the 'etl_sales_pipeline' DAG in Airflow"
