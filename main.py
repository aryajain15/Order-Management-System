from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.routers.users import router as user_router

from sqlalchemy import Column, DateTime, text

from app.models import User
from app.routers.orders import router as order_router
from app.routers.products import router as product_router

from datetime import datetime

print("DATABASE URL:", engine.url)
print("TABLES:", Base.metadata.tables.keys())

print("Creating tables...")
print(Base.metadata.tables.keys())

Base.metadata.create_all(bind=engine)

print("Done creating tables")

app = FastAPI(
    title="Order Management System"
)

app.include_router(user_router)
app.include_router(product_router)
app.include_router(order_router)

@app.get("/")
def home():
    return {
        "message": "Order Management API"
    }

@app.get("/test-db")
def test_db():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
        return {"status": "connected"}

@app.get("/tables")
def tables():
    from sqlalchemy import text

    with engine.connect() as conn:
        result = conn.execute(
            text(
                "SELECT table_name FROM information_schema.tables WHERE table_schema='public'"
            )
        )

        return {
            "tables": [row[0] for row in result]
        }

@app.get("/users-count")
def users_count():
    from sqlalchemy import text

    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT COUNT(*) FROM users")
        )

        return {
            "count": result.scalar()
        }
    
created_at = Column(
    DateTime,
    default=datetime.utcnow
)

created_at = Column(
    DateTime,
    default=datetime.utcnow
)

created_at = Column(
    DateTime,
    default=datetime.utcnow
)