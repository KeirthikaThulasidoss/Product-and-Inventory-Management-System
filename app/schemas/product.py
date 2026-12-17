from pydantic import BaseModel, Field, ConfigDict
from typing import Literal
from datetime import datetime

class ProductCreate(BaseModel):
    name: str = Field(min_length= 3)
    sku : str
    category : Literal["Laptop", "Mobile", "Mouse", "Keyboard"]
    price : float = Field(gt =0)
    description : str | None = Field(default= None, max_length=500)

class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : int
    name : str
    sku : str
    category : str
    price : float
    description : str | None
    created_at : datetime
    updated_at : datetime

class ProductUpdate(BaseModel):
    name: str |None = Field(default=None, min_length = 3)
    sku : str |None = None
    category: Literal["Laptop","Mobile","Mouse","Keyboard"] | None = None
    price : float | None = Field(default=None,gt=0)
    description : str |None = Field(default=None, max_length=500)
    

