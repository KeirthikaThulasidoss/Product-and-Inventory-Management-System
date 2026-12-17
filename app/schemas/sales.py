from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class SalesCreate(BaseModel):
    product_id : int
    quantity_sold : int = Field(gt=0)
    unit_price : float = Field(gt=0)
    customer_name : str | None = None

class SalesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : int 
    product_id : int
    quantity_sold : int
    unit_price : float
    customer_name : str | None
    total_amount : float
    created_at : datetime
