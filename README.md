# auto-parts-warehouse-pipeline-2022

ETL pipeline for integrating warehouse inventory and pricing data across multiple storage systems into a unified PostgreSQL database.  
Designed to automate daily synchronization of stock, pricing, and availability between local ERP systems and the central analytics layer.

---

## Overview

This project demonstrates a practical data engineering workflow:
- **Data extraction** from warehouse JSON feeds and pricing exports  
- **Data normalization** and quality validation  
- **PostgreSQL loading** into staging and history tables  
- **Automated reconciliation reporting** for inventory management  

The solution can operate fully offline using synthetic sample data.

---

## Project Structure

auto-parts-warehouse-pipeline-2022/  
├─ dags/  
│ ├─ warehouse_sync_dag.py — Airflow DAG for warehouse synchronization  
├─ scripts/  
│ ├─ extract_inventory_api.py — Extract data from warehouse JSON feeds  
│ ├─ transform_stock_data.py — Normalize and clean inventory data  
│ ├─ load_to_postgres.py — Load cleaned data into PostgreSQL  
│ ├─ reconcile_reports.py — Generate reconciliation summary report  
│ └─ utils_logger.py — Shared logging configuration  
├─ sql/  
│ ├─ ddl_inventory_schema.sql — PostgreSQL DDL for staging and history tables  
│ ├─ stock_updates.sql — Basic stock aggregation queries  
│ ├─ reconciliation_queries.sql — Analytical reconciliation queries  
│ └─ quality_checks.sql — Null and consistency checks  
├─ sample_data/  
│ ├─ inventory_warehouse_a.json — Synthetic warehouse A dataset  
│ ├─ inventory_warehouse_b.json — Synthetic warehouse B dataset  
│ └─ prices.json — Synthetic pricing feed  
├─ requirements.txt  
├─ .gitignore  
├─ CHANGELOG.md  
└─ README.md  

---

## Usage

To run locally:

```bash
python scripts/extract_inventory_api.py
python scripts/transform_stock_data.py
python scripts/load_to_postgres.py
python scripts/reconcile_reports.py



All logs are written to the console.
If no database connection is configured, results are stored as CSV files under /out/.

Airflow DAG

warehouse_sync_dag — Orchestrates the full extract → transform → load → report process
Runs daily and automatically refreshes warehouse-level data for analytics.

Example SQL
CREATE OR REPLACE VIEW VW_LOW_STOCK_ITEMS AS
SELECT sku, SUM(stock_qty) AS total_stock
FROM staging_inventory
GROUP BY sku
HAVING SUM(stock_qty) < 10;

CREATE OR REPLACE VIEW VW_PRICE_AVG AS
SELECT ROUND(AVG(price), 2) AS avg_price FROM staging_inventory;

Requirements
pandas==1.4.4
requests==2.27.1
sqlalchemy==1.4.36
psycopg2-binary==2.9.3
python-dotenv==0.20.0
apache-airflow==2.3.0


Install dependencies:

pip install -r requirements.txt

Changelog

2022-03-05 — Initial ETL and data extraction

2022-06-14 — Added transformation and cleaning logic

2022-09-22 — Implemented reconciliation report and PostgreSQL loader

Disclaimer

This repository and its contents are for demonstration and educational purposes only.
All datasets are synthetic and do not represent any real warehouses, products, or companies.
No proprietary or confidential information from any employer or client is included
