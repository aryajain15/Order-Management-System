from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import Order, Product, User

from app.schemas import OrderCreate
from app.schemas import OrderResponse

from sqlalchemy import func

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)
@router.post(
    "/",
    response_model=OrderResponse
)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
):

    user = db.query(User).first()

    product = db.query(Product).filter(
        Product.id == order.product_id
    ).first()

    if not product:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if order.quantity > product.stock:

        raise HTTPException(
            status_code=400,
            detail="Insufficient stock"
        )

    product.stock -= order.quantity

    new_order = Order(
        user_id=user.id,
        product_id=product.id,
        quantity=order.quantity,
        status="created"
    )

    db.add(new_order)

    db.commit()

    db.refresh(new_order)

    return new_order

@router.get(
    "/",
    response_model=list[OrderResponse]
)
def get_orders(
    db: Session = Depends(get_db)
):

    return db.query(Order).all()

@router.get(
    "/{order_id}",
    response_model=OrderResponse
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order

@router.patch("/{order_id}/status")
def update_status(
    order_id: int,
    status: str,
    db: Session = Depends(get_db)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    order.status = status

    db.commit()

    return {
        "message": "Status updated"
    }

@router.patch("/{order_id}/status")
def update_status(
    order_id: int,
    status: str,
    db: Session = Depends(get_db)
):

    ALLOWED_STATUS = [
        "created",
        "processed",
        "shipped",
        "delivered",
        "cancelled"
    ]

    if status not in ALLOWED_STATUS:

        raise HTTPException(
            status_code=400,
            detail="Invalid status"
        )

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    order.status = status

    db.commit()

    return {
        "message": "Status updated"
    }
@router.get("/stats/dashboard")
def dashboard(
    db: Session = Depends(get_db)
):

    total_orders = db.query(
        Order
    ).count()

    total_products = db.query(
        Product
    ).count()

    total_users = db.query(
        User
    ).count()

    return {
        "total_orders": total_orders,
        "total_products": total_products,
        "total_users": total_users
    }