USE retail_analytics;

-- =========================================
-- TOP 10 REVENUE GENERATING CUSTOMERS
-- =========================================

SELECT
    c.customer_id,
    ROUND(SUM(p.payment_value), 2) AS total_spent

FROM customers c

JOIN orders o
    ON c.customer_id = o.customer_id

JOIN payments p
    ON o.order_id = p.order_id

GROUP BY c.customer_id

ORDER BY total_spent DESC

LIMIT 10;


-- =========================================
-- TOP 10 BEST SELLING PRODUCTS
-- =========================================

SELECT
    oi.product_id,
    COUNT(*) AS total_sales

FROM order_items oi

GROUP BY oi.product_id

ORDER BY total_sales DESC

LIMIT 10;


-- =========================================
-- MONTHLY ORDER TREND
-- =========================================

SELECT
    DATE_FORMAT(
        order_purchase_timestamp,
        '%Y-%m'
    ) AS month,

    COUNT(order_id) AS total_orders

FROM orders

GROUP BY month

ORDER BY month;


-- =========================================
-- AVERAGE DELIVERY TIME BY STATE
-- =========================================

SELECT
    c.customer_state,

    ROUND(
        AVG(o.delivery_days),
        2
    ) AS avg_delivery_days

FROM customers c

JOIN orders o
    ON c.customer_id = o.customer_id

GROUP BY c.customer_state

ORDER BY avg_delivery_days;


-- =========================================
-- PAYMENT METHOD ANALYSIS
-- =========================================

SELECT
    payment_type,

    COUNT(*) AS total_transactions,

    ROUND(
        SUM(payment_value),
        2
    ) AS total_payment

FROM payments

GROUP BY payment_type

ORDER BY total_payment DESC;


-- =========================================
-- CUSTOMER PURCHASE FREQUENCY
-- =========================================

SELECT
    customer_id,

    COUNT(order_id) AS total_orders

FROM orders

GROUP BY customer_id

ORDER BY total_orders DESC

LIMIT 20;


-- =========================================
-- HIGH VALUE ORDERS
-- =========================================

SELECT
    o.order_id,

    c.customer_id,

    ROUND(
        p.payment_value,
        2
    ) AS order_value

FROM orders o

JOIN customers c
    ON o.customer_id = c.customer_id

JOIN payments p
    ON o.order_id = p.order_id

WHERE p.payment_value > 1000

ORDER BY order_value DESC;