from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Product
from app.schemas import ProductCreate, ProductResponse

from fastapi import HTTPException

from app.dependencies import admin_required

from fastapi import Query

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@router.post(
    "/",
    response_model=ProductResponse
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    current_user = Depends(admin_required)
):

    new_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock
    )

    db.add(new_product)

    db.commit()

    db.refresh(new_product)

    return new_product

@router.get(
    "/",
    response_model=list[ProductResponse]
)
def get_products(
    db: Session = Depends(get_db)
):

    return db.query(Product).all()

@router.get(
    "/",
    response_model=list[ProductResponse]
)
def get_products(
    db: Session = Depends(get_db)
):

    return db.query(Product).all()

@router.put(
    "/{product_id}",
    response_model=ProductResponse
)
def update_product(
    product_id: int,
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    existing_product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not existing_product:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    existing_product.name = product.name
    existing_product.description = product.description
    existing_product.price = product.price
    existing_product.stock = product.stock

    db.commit()

    db.refresh(existing_product)

    return existing_product

@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db.delete(product)

    db.commit()

    return {
        "message": "Product deleted"
    }

@router.get("/search/")
def search_products(
    keyword: str,
    db: Session = Depends(get_db)
):

    return db.query(Product).filter(
        Product.name.ilike(
            f"%{keyword}%"
        )
    ).all()

@router.get("/low-stock/")
def low_stock(
    db: Session = Depends(get_db)
):

    return db.query(Product).filter(
        Product.stock < 5
    ).all()

@router.get("/paginated/")
def get_products_paginated(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    return db.query(Product)\
        .offset(skip)\
        .limit(limit)\
        .all()