from sqlalchemy import Column, Integer, String,ForeignKey, DateTime
from app.database import Base
from datetime import datetime, timezone

class StockHistory(Base):
        __tablename__ = "stock_history"
        id = Column(Integer,primary_key= True, index=True)
        product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
        transaction_type = Column(String, nullable= False) #stock in or stock out
        quantity_change = Column(Integer,nullable= False) #no of unit added or removed
        reference_id = Column(Integer, nullable= True) #it is sales id, how many stock went out cuz of id 5
        remarks = Column(String, nullable= True) #says why the transaction happened
        created_at = Column(DateTime, default=lambda:datetime.now(timezone.utc))
        available_stock = Column(Integer, nullable=False)


