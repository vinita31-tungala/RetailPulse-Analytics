from sqlalchemy import Column, Integer, String, Float, ForeignKey
from src.models import Base


class Payment(Base):
    __tablename__ = "payments"

    payment_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    order_id = Column(
        String(50),
        ForeignKey("orders.order_id")
    )

    payment_sequential = Column(Integer)

    payment_type = Column(String(50))

    payment_installments = Column(Integer)

    payment_value = Column(Float)