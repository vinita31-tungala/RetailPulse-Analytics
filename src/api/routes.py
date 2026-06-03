

# src/api/routes.py


from flask import Blueprint, jsonify

from src.analytics.sales_analysis import (
    get_monthly_revenue,
    get_revenue_by_state
)

from src.analytics.customer_analysis import (
    get_top_customers
)

from src.analytics.product_analysis import (
    get_top_products,
    get_low_products,
    get_product_revenue
)

from src.analytics.product_analysis import (
    get_top_products,
    get_low_products,
    get_product_revenue
)

from src.analytics.payment_analysis import (
    get_payment_analysis
)

from src.analytics.kpi_analysis import (
    get_kpis
)

from src.analytics.order_analysis import (
    get_monthly_orders,
    get_order_status_distribution,
    get_delivery_performance,
    get_delayed_orders
)

from src.analytics.product_analysis import (
    get_low_products,
    get_product_revenue
)

from src.analytics.insights_analysis import (
    get_business_insights
)


api = Blueprint(
    'api',
    __name__
)


# =====================================================
# DASHBOARD ROUTES
# =====================================================

@api.route('/monthly-revenue')
def monthly_revenue():

    df = get_monthly_revenue()

    return jsonify(
        df.to_dict(orient='records')
    )


@api.route('/top-products')
def top_products():

    df = get_top_products()

    return jsonify(
        df.to_dict(orient='records')
    )


@api.route('/payment-analysis')
def payment_analysis():

    df = get_payment_analysis()

    return jsonify(
        df.to_dict(orient='records')
    )


@api.route('/revenue-by-state')
def revenue_by_state():

    df = get_revenue_by_state()

    return jsonify(
        df.to_dict(orient='records')
    )


@api.route('/top-customers')
def top_customers():

    df = get_top_customers()

    return jsonify(
        df.to_dict(orient='records')
    )


@api.route('/kpis')
def kpis():

    data = get_kpis()

    return jsonify(data)


# =====================================================
# ORDERS ROUTES
# =====================================================

@api.route('/monthly-orders')
def monthly_orders():

    df = get_monthly_orders()

    return jsonify(
        df.to_dict(orient='records')
    )


@api.route('/order-status')
def order_status():

    df = get_order_status_distribution()

    return jsonify(
        df.to_dict(orient='records')
    )


@api.route('/delivery-performance')
def delivery_performance():

    df = get_delivery_performance()

    return jsonify(
        df.to_dict(orient='records')
    )


@api.route('/delayed-orders')
def delayed_orders():

    df = get_delayed_orders()

    return jsonify(
        df.to_dict(orient='records')
    )


# =====================================================
# PRODUCT ROUTES
# =====================================================

@api.route('/low-products')
def low_products():

    df = get_low_products()

    return jsonify(
        df.to_dict(orient='records')
    )


@api.route('/product-revenue')
def product_revenue():

    df = get_product_revenue()

    return jsonify(
        df.to_dict(orient='records')
    )


# =====================================================
# INSIGHTS ROUTES
# =====================================================

@api.route('/business-insights')
def business_insights():

    df = get_business_insights()

    return jsonify(
        df.to_dict(orient='records')
    )


