```sql

-- SQL Analysis Queries
-- Retail ETL Projecy

-- 1. Total Revenue Generated
SELECT
    SUM(amount) AS total_revenue
FROM sales;


-- 2. City with Highest Number of Customers
SELECT
    city,
    COUNT(customer_id) AS total_customers
FROM customers
GROUP BY city
ORDER BY total_customers DESC
LIMIT 1;


-- 3. Sales Report (Customer + Product + Amount + Date)
SELECT
    c.customer_name,
    p.product_name,
    s.amount,
    s.order_date
FROM customers c
INNER JOIN sales s
    ON c.customer_id = s.customer_id
INNER JOIN products p
    ON p.product_id = s.product_id
ORDER BY s.order_date DESC;


-- 4. Product with Highest Revenue
SELECT
    p.product_name,
    SUM(s.amount) AS total_revenue
FROM products p
INNER JOIN sales s
    ON p.product_id = s.product_id
GROUP BY p.product_name
ORDER BY total_revenue DESC
LIMIT 1;


-- 5. Customer Who Spent the Most
SELECT
    c.customer_name,
    SUM(s.amount) AS total_spend
FROM customers c
INNER JOIN sales s
    ON c.customer_id = s.customer_id
GROUP BY c.customer_name
ORDER BY total_spend DESC
LIMIT 1;
```

