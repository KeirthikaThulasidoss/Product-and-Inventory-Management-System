from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.product import Product
from app.models.inventory import Inventory
from app.schemas.inventory import InventoryCreate, InventoryResponse, InventoryUpdate, StockIn, StockOut
from app.models.stock_history import StockHistory
from app.schemas.stock_history import StockHistoryResponse


router = APIRouter()

@router.post("/inventory", response_model=InventoryResponse)
def create_inventory(inventory: InventoryCreate, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == inventory.product_id).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    existing_inventory = db.query(Inventory).filter(Inventory.product_id == inventory.product_id).first()

    if existing_inventory is not None:
      raise HTTPException(status_code=409,detail="Inventory already exists for this product")

    db_inventory = Inventory(**inventory.model_dump())

    db.add(db_inventory)
    db_history = StockHistory(product_id=inventory.product_id,transaction_type="INITIAL_STOCK",
    quantity_change=inventory.quantity,available_stock=inventory.quantity,remarks="Initial stock added")
    db.add(db_history)
    db.commit()
    db.refresh(db_inventory)

    return db_inventory

@router.get("/inventory", response_model=list[InventoryResponse])
def get_inventory(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    inventory = db.query(Inventory).offset(
        (page - 1) * page_size
    ).limit(page_size).all()

    return inventory

@router.get("/inventory/low-stock", response_model=list[InventoryResponse])
def get_low_stock(db: Session = Depends(get_db)):

    inventory = db.query(Inventory).filter(
        Inventory.quantity <= Inventory.low_stock_threshold
    ).all()

    return inventory

@router.get("/inventory/{product_id}", response_model=InventoryResponse)
def get_inventory_by_product(product_id: int, db: Session = Depends(get_db)):

    inventory = db.query(Inventory).filter(Inventory.product_id == product_id).first()

    if inventory is None:
        raise HTTPException(status_code=404, detail="Inventory not found")

    return inventory

@router.put("/inventory/{inventory_id}", response_model=InventoryResponse)
def update_inventory(inventory_id: int, inventory_data: InventoryUpdate, db: Session = Depends(get_db)):

    inventory = db.query(Inventory).filter(Inventory.id == inventory_id).first()

    if inventory is None:
        raise HTTPException(status_code=404, detail="Inventory not found")
    
    old_quantity = int(getattr(inventory, "quantity"))
    update_data = inventory_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(inventory, key, value)
    quantity_change = int(getattr(inventory, "quantity")) - old_quantity

    if quantity_change != 0:
          db_history = StockHistory(
        product_id=inventory.product_id,
        transaction_type="ADJUSTMENT",
        quantity_change=quantity_change,
        available_stock=inventory.quantity,
        remarks="Stock quantity updated"
    )

    db.add(db_history)

    db.commit()
    db.refresh(inventory)

    return inventory

@router.get("/inventory/{product_id}/history", response_model=list[StockHistoryResponse])
def get_stock_history(product_id: int, db: Session = Depends(get_db)):

    history = db.query(StockHistory).filter(StockHistory.product_id == product_id).all()

    return history

@router.post("/inventory/{product_id}/stock-in", response_model= InventoryResponse)
def stock_in(product_id : int, stock_data: StockIn, db : Session = Depends(get_db)):
    inventory = db.query(Inventory).filter(Inventory.product_id == product_id).first()
    if inventory is None:
        raise HTTPException(status_code=404, detail="Product not found")
    setattr(inventory,"quantity",int(getattr(inventory, "quantity")) + stock_data.quantity)
    db_history = StockHistory(product_id=product_id,
                              transaction_type="NEW_STOCK",
                              quantity_change=stock_data.quantity,
                              available_stock=int(getattr(inventory, "quantity")),
                              remarks=stock_data.remarks)
    db.add(db_history)
    db.commit()
    db.refresh(inventory)
    return inventory

@router.post("/inventory/{product-id}/stock-out", response_model=InventoryResponse)
def stock_out(product_id : int, stock_data: StockOut, db : Session = Depends(get_db)):
    inventory = db.query(Inventory).filter(Inventory.product_id == product_id).first()
    if inventory is None:
        raise HTTPException(status_code = 404, detail="Product not found")

    if stock_data.quantity > int(getattr(inventory, "quantity")):
         raise HTTPException(status_code=400,detail="Insufficient stock available")
    setattr(inventory,"quantity",int(getattr(inventory, "quantity")) - stock_data.quantity)
    db_history = StockHistory(product_id=product_id,
                              transaction_type="ADJUSTMENT",
                              quantity_change=-stock_data.quantity,
                              available_stock=int(getattr(inventory, "quantity")),
                              remarks=stock_data.remarks)
    db.add(db_history)
    db.commit()
    db.refresh(inventory)
    
    return inventory
    