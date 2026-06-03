from sqlalchemy import Column, String
from src.models import Base


class Product(Base):
    __tablename__ = "products"

    product_id = Column(String(50), primary_key=True)