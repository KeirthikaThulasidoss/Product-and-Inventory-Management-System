from sqlalchemy import Column, Integer, DateTime, ForeignKey
from app.database import Base
from datetime import datetime, timezone

class Inventory (Base):
    __tablename__ = "inventory"
    id = Column(Integer, primary_key=True,index=True)
    product_id = Column(Integer, ForeignKey("products.id"),nullable=False)
    quantity = Column(Integer,default=0, nullable=False)
    low_stock_threshold = Column(Integer, default= 5, nullable=False )
    last_updated = Column(DateTime, default=lambda: datetime.now(timezone.utc),
                          onupdate=lambda: datetime.now(timezone.utc))
    