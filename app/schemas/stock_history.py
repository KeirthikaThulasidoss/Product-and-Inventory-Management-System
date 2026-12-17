from pydantic import BaseModel, ConfigDict
from datetime import datetime

class StockHistoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes= True)
    id : int
    product_id : int
    transaction_type : str
    quantity_change : int
    available_stock : int
    reference_id : int | None
    remarks : str | None
    created_at : datetime

