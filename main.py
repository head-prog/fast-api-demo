from fastapi import Depends, FastAPI
from db import SessionLocal, engine
import db_model
from models import Product
from sqlalchemy.orm import Session
from sqlalchemy import text
from db_model import Product as ProductDB

app = FastAPI() 

db_model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return {"message": "Hello, World!"}
products = [
    {"id": 1, "name": "Product 1", "description": "Description 1", "price": 10.0, "quantity": 100},
    {"id": 2, "name": "Product 2", "description": "Description 2", "price": 20.0, "quantity": 200},
    {"id": 3, "name": "Product 3", "description": "Description 3", "price": 30.0, "quantity": 300},
]

def init_db():
    db = SessionLocal()
    count = db.query(ProductDB).count()
    if count > 0:
        db.close()
        return
    for prod in products:
        product = ProductDB(
            name=prod["name"],
            description=prod["description"],
            price=prod["price"],
            quantity=prod["quantity"]
        )
        db.add(product)
    db.commit()
    # Reset the sequence to the correct next value
    db.execute(text("SELECT setval(pg_get_serial_sequence('products', 'id'), (SELECT MAX(id) FROM products) + 1)"))
    db.commit()
    db.close()
init_db()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    products = db.query(ProductDB).all()
    return products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(ProductDB).filter(ProductDB.id == id).first()
    if product is None:
        return {"error": "Product not found"}
    return product

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    product_db = ProductDB(
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return {"message": "Product added successfully", "product": product_db}

@app.put("/product/{id}")
def update_product(id:int, product:Product, db: Session = Depends(get_db)):
    product_db = db.query(ProductDB).filter(ProductDB.id == id).first()
    if product_db is None:
        return {"error": "Product not found"}
    product_db.name = product.name
    product_db.description = product.description
    product_db.price = product.price
    product_db.quantity = product.quantity
    db.commit()
    db.refresh(product_db)
    return {"message": "Product updated successfully", "product": product_db}

@app.delete("/product/{id}")
def delete_product(id:int, db: Session = Depends(get_db)):
    product_db = db.query(ProductDB).filter(ProductDB.id == id).first()
    if product_db is None:
        return {"error": "Product not found"}
    db.delete(product_db)
    db.commit()
    return {"message": "Product deleted successfully"}
