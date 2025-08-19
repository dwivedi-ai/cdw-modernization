# Dashboard Data

This folder contains exported data from the ETL pipeline for creating business intelligence dashboards.

## Data Files

- **`sales_data.csv`** - 29 individual sales transactions with full details
- **`sales_by_region.csv`** - Regional performance summary (4 regions)
- **`sales_by_product.csv`** - Product analytics summary (6 products)

## Quick Tableau Setup

1. Download [Tableau Public](https://public.tableau.com/) (free)
2. Open Tableau → Connect to Data → Text file
3. Select any CSV file from this folder
4. Create visualizations with the live ETL data

## Sample Data Insights

**Regional Performance:**
- Asia: $8,119.53 revenue (10 orders)
- North America: $5,709.66 revenue (9 orders) 
- Europe: $4,769.78 revenue (9 orders)

**Top Products:**
- Laptop: $8,999.91 total revenue
- Monitor: $3,899.87 total revenue
- Headphones: $2,249.85 total revenue

## Dashboard Implementation

- Revenue by region (bar chart)
- Sales trends over time (line chart)  
- Product performance ranking
- Regional market share analysis
