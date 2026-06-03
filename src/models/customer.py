from sqlalchemy import Column, String
from src.models import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(String(50), primary_key=True)
    customer_unique_id = Column(String(50))
    customer_city = Column(String(100))
    customer_state = Column(String(10))