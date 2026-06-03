import pandas as pd


# =====================================================
# TRANSFORM ORDERS
# =====================================================

def transform_orders(orders):

    print("Transforming order dates...")

    date_cols = [
        'order_purchase_timestamp',
        'order_approved_at',
        'order_delivered_customer_date',
        'order_estimated_delivery_date'
    ]

    for col in date_cols:

        if col in orders.columns:

            orders[col] = pd.to_datetime(
                orders[col],
                errors='coerce'
            )

    # Delivery days calculation
    orders['delivery_days'] = (
        orders['order_delivered_customer_date']
        - orders['order_purchase_timestamp']
    ).dt.days

    return orders


# =====================================================
# CLEAN CUSTOMERS
# =====================================================

def clean_customers(customers):

    print("Cleaning customers...")

    customers = customers.dropna(
        subset=['customer_id']
    )

    customers = customers.drop_duplicates(
        subset=['customer_id']
    )

    # Clean text columns
    text_cols = [
        'customer_city',
        'customer_state'
    ]

    for col in text_cols:

        if col in customers.columns:

            customers[col] = (
                customers[col]
                .astype(str)
                .str.strip()
                .str.lower()
            )

    return customers


# =====================================================
# CLEAN PRODUCTS
# =====================================================

def clean_products(products):

    print("Cleaning products...")

    products = products.dropna(
        subset=['product_id']
    )

    products = products.drop_duplicates(
        subset=['product_id']
    )

    # Fill missing categories
    if 'product_category_name' in products.columns:

        products['product_category_name'] = (
            products['product_category_name']
            .fillna('unknown')
            .astype(str)
            .str.strip()
            .str.lower()
        )

    return products


# =====================================================
# CLEAN ORDERS
# =====================================================

def clean_orders(orders):

    print("Cleaning orders...")

    orders = orders.dropna(
        subset=['order_id']
    )

    orders = orders.drop_duplicates(
        subset=['order_id']
    )

    return orders


# =====================================================
# CLEAN ORDER ITEMS
# =====================================================

def clean_order_items(order_items):

    print("Cleaning order items...")

    order_items = order_items.dropna(
        subset=['order_id', 'product_id']
    )

    order_items = order_items.drop_duplicates()

    # Convert price columns
    numeric_cols = [
        'price',
        'freight_value'
    ]

    for col in numeric_cols:

        if col in order_items.columns:

            order_items[col] = pd.to_numeric(
                order_items[col],
                errors='coerce'
            )

    return order_items


# =====================================================
# CLEAN PAYMENTS
# =====================================================

def clean_payments(payments):

    print("Cleaning payments...")

    payments = payments.dropna(
        subset=['order_id']
    )

    payments = payments.drop_duplicates()

    # Convert payment value
    if 'payment_value' in payments.columns:

        payments['payment_value'] = pd.to_numeric(
            payments['payment_value'],
            errors='coerce'
        )

    return payments