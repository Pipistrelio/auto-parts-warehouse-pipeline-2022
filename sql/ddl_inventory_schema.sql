CREATE TABLE IF NOT EXISTS staging_inventory (
    sku TEXT,
    warehouse TEXT,
    stock_qty INT,
    price NUMERIC(10,2),
    updated_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS inventory_history (
    sku TEXT,
    stock_qty INT,
    price NUMERIC(10,2),
    sync_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
