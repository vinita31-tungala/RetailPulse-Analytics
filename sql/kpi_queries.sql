#TOTAL REVENUE
SELECT
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM payments;
#TOTAL ORDERS
SELECT
    COUNT(*) AS total_orders
FROM orders;
#AVERAGE ORDER VALUE
SELECT
    ROUND(AVG(payment_value), 2) AS avg_order_value
FROM payments;
#TOP 10 STATES BY SALES
SELECT
    c.customer_state,
    ROUND(SUM(p.payment_value), 2) AS revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN payments p
    ON o.order_id = p.order_id
GROUP BY c.customer_state
ORDER BY revenue DESC
LIMIT 10;
#MONTHLY SALES TREND
SELECT
    DATE_FORMAT(
        order_purchase_timestamp,
        '%Y-%m'
    ) AS month,

    ROUND(SUM(payment_value), 2) AS revenue

FROM orders o
JOIN payments p
    ON o.order_id = p.order_id

GROUP BY month
ORDER BY month;
