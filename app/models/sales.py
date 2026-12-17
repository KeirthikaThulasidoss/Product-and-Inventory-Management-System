from sqlalchemy import Integer, Column, Float,DateTime, String, ForeignKey
from app.database import Base
from datetime import datetime, timezone

class Sales(Base):

    __tablename__ = "sales"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"),nullable=False)
    quantity_sold = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    customer_name= Column(String,nullable=True)
    total_amount = Column(Float,nullable=False)
    created_at = Column(DateTime, default=lambda:datetime.now(timezone.utc))

    