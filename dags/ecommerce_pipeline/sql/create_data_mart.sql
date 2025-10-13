CREATE TABLE IF NOT EXISTS product_category_mart AS
SELECT
    category,
    COUNT(*) AS total_products,
    ROUND(AVG(price)::numeric, 2) AS avg_price,
    MIN(price) AS min_price,
    MAX(price) AS max_price
FROM products_cleaned
GROUP BY category;