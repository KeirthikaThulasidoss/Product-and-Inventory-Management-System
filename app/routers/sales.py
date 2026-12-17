
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.sales import Sales
from app.models.product import Product
from app.models.inventory import Inventory
from app.models.stock_history import StockHistory
from datetime import datetime, time, timedelta, date
from app.schemas.sales import SalesCreate, SalesResponse


router = APIRouter()

@router.post("/sales", response_model=SalesResponse)
def create_sale(sale: SalesCreate, db: Session = Depends(get_db)):
    product= db.query(Product).filter(getattr(Product, "id") == sale.product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    
    inventory = db.query(Inventory).filter(
        Inventory.product_id == sale.product_id
    ).first()

    if inventory is None:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    available_quantity = int(getattr(inventory, "quantity"))

    if sale.quantity_sold > available_quantity:
        raise HTTPException(
            status_code=400,
            detail="Insufficient stock available"
        )
        
    total_amount = sale.quantity_sold * sale.unit_price
    db_sale = Sales(product_id=sale.product_id,
                quantity_sold=sale.quantity_sold,
                unit_price=sale.unit_price,
                customer_name=sale.customer_name,
                total_amount=total_amount )
    db.add(db_sale)
    db.flush()
   

    setattr(inventory,"quantity", available_quantity- sale.quantity_sold)

    db_history = StockHistory(
        product_id=sale.product_id,
        transaction_type="SALE",
        quantity_change=-sale.quantity_sold,
        available_stock=available_quantity - sale.quantity_sold,
        reference_id=db_sale.id,
        remarks=f"Sale to {sale.customer_name}" if sale.customer_name else "Product sold")

    db.add(db_history)
    db.commit()
    db.refresh(db_sale)

    return db_sale


@router.get("/sales", response_model=list[SalesResponse])
def get_sales(
    start_date: date | None = None,
    end_date: date | None = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    query = db.query(Sales)

    if start_date is not None and end_date is not None:
        if start_date > end_date:
            raise HTTPException(
                status_code=400,
                detail="Start date cannot be after end date"
            )

    if start_date is not None:
        query = query.filter(
            Sales.created_at >= datetime.combine(start_date, time.min)
        )

    if end_date is not None:
        next_day = end_date + timedelta(days=1)

        query = query.filter(
            Sales.created_at < datetime.combine(next_day, time.min)
        )

    sales = query.offset(
        (page - 1) * page_size
    ).limit(page_size).all()

    return sales

@router.get("/sales/summary")
def get_sales_summary(db: Session = Depends(get_db)):
    total_sales = db.query(Sales).count()

    total_quantity_sold = db.query(Sales.quantity_sold).all()

    total_quantity_sold = sum(sale[0] for sale in total_quantity_sold)

    total_revenue = db.query(Sales).with_entities(Sales.total_amount).all()

    total_revenue = sum(sale[0] for sale in total_revenue)

    return {
        "total_sales": total_sales,
        "total_quantity_sold": total_quantity_sold,
        "total_revenue": total_revenue
    }

@router.get("/sales/{sale_id}", response_model=SalesResponse)
def get_sale_by_id(sale_id: int, db: Session = Depends(get_db)):

    sale = db.query(Sales).filter(
        Sales.id == sale_id
    ).first()

    if sale is None:
        raise HTTPException(
            status_code=404,
            detail="Sale not found"
        )

    return sale



