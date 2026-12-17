from fastapi import APIRouter
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, Query
from app.database import get_db 
from app.models.sales import Sales
from app.models.inventory import Inventory
from app.models.stock_history import StockHistory
from sqlalchemy import or_

router = APIRouter()

@router.post("/products",response_model=ProductResponse)

def create_product(product:ProductCreate, db:Session=Depends(get_db) ):

  existing_product = db.query(Product).filter(Product.sku == product.sku).first()

  if existing_product is not None:
     raise HTTPException(
        status_code=409,
        detail="SKU already exists"
    )
  db_product= Product(**product.model_dump())
  db.add(db_product)
  db.commit()
  db.refresh(db_product)
  return db_product


@router.get("/products", response_model=list[ProductResponse])
def get_product(
    search: str | None = None,
    name: str | None = None,
    category: str | None = None,
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    query = db.query(Product)

    if search:
        query = query.filter(
            or_(
                Product.name.ilike(f"%{search}%"),
                Product.sku.ilike(f"%{search}%")
            )
        )

    if name:
        query = query.filter(Product.name.ilike(f"%{name}%"))

    if category:
        query = query.filter(Product.category.ilike(category))

    if min_price is not None and max_price is not None:
        if min_price > max_price:
            raise HTTPException(
                status_code=400,
                detail="Minimum price cannot be greater than maximum price"
            )

    if min_price is not None:
        query = query.filter(Product.price >= min_price)

    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    products = query.order_by(Product.id).offset(
        (page - 1) * page_size
    ).limit(page_size).all()

    return products


@router.get("/products/{product_id}",response_model=ProductResponse)
def get_products(product_id: int, db: Session = Depends(get_db)):
   product = db.query(Product).filter(Product.id == product_id).first()
   
   if product is None:
    raise HTTPException(status_code =404, detail ="Product not found")
   return product

@router.put("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product_data: ProductUpdate, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == product_id).first()

    # Check whether product exists
    if product is None:
        raise HTTPException(status_code=404,detail="Product not found")

    # Check whether the new SKU is already used by another product
    if product_data.sku is not None:
        existing_product = db.query(Product).filter(Product.sku == product_data.sku,
            Product.id != product_id).first()

        if existing_product is not None:
            raise HTTPException(status_code=409,detail="SKU already exists")

    # Update product details
    update_data = product_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)

    return product

@router.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    # Check whether inventory exists for this product
    inventory = db.query(Inventory).filter(Inventory.product_id == product_id).first()

    # Check whether sales exist for this product
    sales = db.query(Sales).filter(Sales.product_id == product_id).first()

    if inventory is not None or sales is not None:
      raise HTTPException(status_code=409,detail="Cannot delete product because inventory or sales records exist")

    history = db.query(StockHistory).filter(StockHistory.product_id == product_id).first()

    if history is not None:
     raise HTTPException(status_code=409,detail="Cannot delete product because stock history records exist")

    db.delete(product)
    db.commit()

    return {"message": "Product deleted successfully"}