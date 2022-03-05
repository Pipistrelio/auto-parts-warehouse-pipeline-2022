SELECT sku, SUM(stock_qty) AS total_stock
FROM staging_inventory
GROUP BY sku
ORDER BY total_stock ASC;

SELECT COUNT(DISTINCT sku) AS total_products FROM staging_inventory;

