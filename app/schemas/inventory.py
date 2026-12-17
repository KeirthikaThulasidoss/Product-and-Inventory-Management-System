from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class InventoryCreate(BaseModel):
    product_id : int
    quantity : int = Field(ge=0)
    low_stock_threshold : int = Field(default=5, ge=0) 

class InventoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : int
    product_id : int
    quantity : int
    low_stock_threshold : int
    last_updated : datetime

class InventoryUpdate(BaseModel):
    quantity: int | None = Field(default=None, ge=0)
    low_stock_threshold: int | None = Field(default=None, ge=0)

class StockIn(BaseModel):
    quantity: int = Field(gt=0)
    remarks: str | None = None

class StockOut(BaseModel):
    quantity: int = Field(gt=0)
    remarks: str | None = None