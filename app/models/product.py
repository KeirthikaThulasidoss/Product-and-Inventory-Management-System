from sqlalchemy import Column, Integer,String,Float,DateTime
from app.database import Base 
from datetime import datetime, timezone

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String, nullable=False)
    description = Column(String,nullable=True)
    sku = Column(String, unique=True,nullable=False,index=True)
    category = Column(String,nullable=False)
    price = Column(Float,nullable=False)
    created_at = Column(DateTime,default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default = lambda: datetime.now(timezone.utc),
                        onupdate= lambda :datetime.now(timezone.utc))