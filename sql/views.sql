USE retail_analytics;

CREATE VIEW customer_order_summary AS

SELECT
    c.customer_id,
    c.customer_state,
    COUNT(o.order_id) AS total_orders,
    ROUND(SUM(p.payment_value), 2) AS total_spent

FROM customers c

JOIN orders o
    ON c.customer_id = o.customer_id

JOIN payments p
    ON o.order_id = p.order_id

GROUP BY
    c.customer_id,
    c.customer_state;