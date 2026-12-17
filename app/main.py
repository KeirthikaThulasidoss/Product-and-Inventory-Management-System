from fastapi import FastAPI
from app.database import Base, engine
from app.models.inventory import Inventory
from app.models.product import Product 
from app.models.sales import Sales
from app.models.stock_history import StockHistory
from app.routers import product, inventory, sales


app = FastAPI()
app.include_router(product.router)
app.include_router(inventory.router)
app.include_router(sales.router)
Base.metadata.create_all(bind = engine)

@app.get("/")
def home():
    return {" message " : "  Welcome to Product and Inventory Management System "}