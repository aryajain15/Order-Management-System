from pydantic import BaseModel
from pydantic import EmailStr


class UserCreate(BaseModel):

    username: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):

    id: int
    username: str
    email: str
    role: str

    class Config:
        from_attributes = True

class LoginRequest(BaseModel):

    email: EmailStr
    password: str

class ProductCreate(BaseModel):

    name: str
    description: str
    price: float
    stock: int


class ProductResponse(BaseModel):

    id: int
    name: str
    description: str
    price: float
    stock: int

    class Config:
        from_attributes = True

class OrderCreate(BaseModel):

    product_id: int
    quantity: int


class OrderResponse(BaseModel):

    id: int
    user_id: int
    product_id: int
    quantity: int
    status: str

    class Config:
        from_attributes = True