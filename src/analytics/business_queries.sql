-- =====================================================
-- BUSINESS QUERIES FOR RETAIL ANALYTICS PROJECT
-- =====================================================

USE retail_db;

-- =====================================================
-- 1. TOTAL REVENUE
-- =====================================================

SELECT
    ROUND(SUM(price), 2) AS total_revenue
FROM order_items;


-- =====================================================
-- 2. TOTAL NUMBER OF ORDERS
-- =====================================================

SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM orders;


-- =====================================================
-- 3. TOTAL CUSTOMERS
-- =====================================================

SELECT
    COUNT(DISTINCT customer_id) AS total_customers
FROM customers;


-- =====================================================
-- 4. AVERAGE ORDER VALUE
-- =====================================================

SELECT
    ROUND(AVG(payment_value), 2)
    AS average_order_value
FROM payments;


-- =====================================================
-- 5. TOP 10 STATES BY REVENUE
-- =====================================================

SELECT
    c.customer_state,
    ROUND(SUM(oi.price), 2) AS revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_state
ORDER BY revenue DESC
LIMIT 10;


-- =====================================================
-- 6. TOP 10 CITIES BY REVENUE
-- =====================================================

SELECT
    c.customer_city,
    ROUND(SUM(oi.price), 2) AS revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_city
ORDER BY revenue DESC
LIMIT 10;


-- =====================================================
-- 7. TOP 10 PRODUCT CATEGORIES
-- =====================================================

SELECT
    p.product_category_name,
    COUNT(*) AS total_sales
FROM products p
JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.product_category_name
ORDER BY total_sales DESC
LIMIT 10;


-- =====================================================
-- 8. TOP 10 BEST SELLING PRODUCTS
-- =====================================================

SELECT
    product_id,
    COUNT(*) AS total_orders
FROM order_items
GROUP BY product_id
ORDER BY total_orders DESC
LIMIT 10;


-- =====================================================
-- 9. MONTHLY REVENUE TREND
-- =====================================================

SELECT
    DATE_FORMAT(
        o.order_purchase_timestamp,
        '%Y-%m'
    ) AS month,
    ROUND(SUM(oi.price), 2) AS monthly_revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY month
ORDER BY month;


-- =====================================================
-- 10. YEARLY REVENUE TREND
-- =====================================================

SELECT
    YEAR(order_purchase_timestamp) AS year,
    ROUND(SUM(oi.price), 2) AS yearly_revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY year
ORDER BY year;


-- =====================================================
-- 11. MONTHLY ORDER COUNT
-- =====================================================

SELECT
    DATE_FORMAT(
        order_purchase_timestamp,
        '%Y-%m'
    ) AS month,
    COUNT(order_id) AS total_orders
FROM orders
GROUP BY month
ORDER BY month;


-- =====================================================
-- 12. PAYMENT TYPE DISTRIBUTION
-- =====================================================

SELECT
    payment_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(payment_value), 2)
        AS total_payment
FROM payments
GROUP BY payment_type
ORDER BY total_payment DESC;


-- =====================================================
-- 13. ORDER STATUS DISTRIBUTION
-- =====================================================

SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;


-- =====================================================
-- 14. TOP 10 CUSTOMERS BY SPENDING
-- =====================================================

SELECT
    c.customer_id,
    ROUND(SUM(oi.price), 2) AS total_spent
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_id
ORDER BY total_spent DESC
LIMIT 10;


-- =====================================================
-- 15. CUSTOMER PURCHASE FREQUENCY
-- =====================================================

SELECT
    customer_id,
    COUNT(order_id) AS total_orders
FROM orders
GROUP BY customer_id
ORDER BY total_orders DESC
LIMIT 10;


-- =====================================================
-- 16. DAILY SALES TREND
-- =====================================================

SELECT
    DATE(o.order_purchase_timestamp)
        AS order_date,
    ROUND(SUM(oi.price), 2)
        AS daily_sales
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY order_date
ORDER BY order_date;


-- =====================================================
-- 17. AVERAGE PAYMENT VALUE BY TYPE
-- =====================================================

SELECT
    payment_type,
    ROUND(AVG(payment_value), 2)
        AS avg_payment
FROM payments
GROUP BY payment_type
ORDER BY avg_payment DESC;


-- =====================================================
-- 18. HIGHEST VALUE ORDERS
-- =====================================================

SELECT
    order_id,
    ROUND(SUM(price), 2)
        AS total_order_value
FROM order_items
GROUP BY order_id
ORDER BY total_order_value DESC
LIMIT 10;


-- =====================================================
-- 19. TOTAL SALES BY STATE
-- =====================================================

SELECT
    c.customer_state,
    COUNT(oi.order_id) AS total_items_sold
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_state
ORDER BY total_items_sold DESC;


-- =====================================================
-- 20. REPEAT CUSTOMERS
-- =====================================================

SELECT
    customer_id,
    COUNT(order_id) AS order_count
FROM orders
GROUP BY customer_id
HAVING order_count > 1
ORDER BY order_count DESC;


-- =====================================================
-- END OF FILE
-- =====================================================