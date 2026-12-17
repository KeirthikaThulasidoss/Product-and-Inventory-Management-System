# Product and Inventory Management System

## Project Overview

The Product and Inventory Management System is a REST API application developed using FastAPI and Python. It helps small businesses manage products, track inventory, monitor stock movements, and record sales.

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn
- Swagger UI

## Features

### 1. Product Management
- Create new products.
- Retrieve all products and individual products.
- Update product details.
- Delete products.
- Search products by name or SKU.
- Filter products by category and price range.
- Pagination support.
- Duplicate SKU validation.

### 2. Inventory Management
- Create inventory records for products.
- Retrieve inventory records.
- Update stock quantities and low-stock thresholds.
- Prevent duplicate inventory records.
- Monitor low-stock products.
- Retrieve inventory by product ID.

### 3. Stock Management
- Stock-in operations.
- Stock-out operations.
- Prevent stock-out when available quantity is insufficient.
- Maintain stock movement history.
- Automatically record inventory adjustments.

### 4. Sales Management
- Create sales records.
- Retrieve all sales and individual sales.
- Automatically reduce inventory after a sale.
- Prevent sales when stock is insufficient.
- Calculate total sales amount.
- Filter sales by date.
- Generate sales summary.

### 5. Stock History
- Record initial stock.
- Record new stock additions.
- Record inventory adjustments.
- Record sales-related stock reductions.
- Track available stock after each movement.

## Project Structure

```text
app/
├── main.py
├── database.py
├── models/
├── schemas/
└── routers/

requirements.txt
README.md
.gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/KeirthikaThulasidoss/Product-and-Inventory-Management-System
```

### 2. Navigate to the project directory

```bash
cd Product-and-Inventory-Management-System
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the application is running, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Database

The application uses SQLite for data storage and SQLAlchemy as the ORM for database operations.

## Author

Developed as a Product and Inventory Management System project.