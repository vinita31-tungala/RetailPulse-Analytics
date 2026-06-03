from sqlalchemy import create_engine
import os

from src.models import Base

from src.models.customer import Customer
from src.models.orders import Order
from src.models.order_items import OrderItem
from src.models.payments import Payment
from src.models.products import Product


DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "root123")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "retail_db")


def get_engine():
    database_url = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
    engine = create_engine(database_url, pool_pre_ping=True)
    return engine


def create_tables():
    engine = get_engine()

    try:
        print("Creating tables...")

        # This is the IMPORTANT line
        Base.metadata.create_all(engine)

        print("All tables created successfully.")

    except Exception as e:
        print("Error while creating tables:", e)


if __name__ == "__main__":
    create_tables()