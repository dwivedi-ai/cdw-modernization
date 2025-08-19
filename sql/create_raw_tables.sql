-- Raw sales table for ingesting CSV data
CREATE SCHEMA IF NOT EXISTS raw;

CREATE TABLE IF NOT EXISTS raw.sales (
    order_id VARCHAR(50),
    order_date VARCHAR(50),
    region VARCHAR(100),
    product VARCHAR(200),
    quantity INTEGER,
    unit_price DECIMAL(10,2),
    total_sales DECIMAL(10,2)
);
