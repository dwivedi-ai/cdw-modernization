-- Curated sales table for cleaned and transformed data
CREATE SCHEMA IF NOT EXISTS curated;

CREATE TABLE IF NOT EXISTS curated.sales (
    order_id VARCHAR(50) PRIMARY KEY,
    order_date DATE,
    region VARCHAR(100),
    product VARCHAR(200),
    quantity INTEGER,
    unit_price DECIMAL(10,2),
    total_sales DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Aggregated sales by region
CREATE TABLE IF NOT EXISTS curated.sales_by_region (
    region VARCHAR(100),
    total_orders INTEGER,
    total_quantity INTEGER,
    total_revenue DECIMAL(15,2),
    avg_order_value DECIMAL(10,2),
    report_date DATE DEFAULT CURRENT_DATE,
    PRIMARY KEY (region, report_date)
);

-- Aggregated sales by product
CREATE TABLE IF NOT EXISTS curated.sales_by_product (
    product VARCHAR(200),
    total_orders INTEGER,
    total_quantity INTEGER,
    total_revenue DECIMAL(15,2),
    avg_unit_price DECIMAL(10,2),
    report_date DATE DEFAULT CURRENT_DATE,
    PRIMARY KEY (product, report_date)
);
