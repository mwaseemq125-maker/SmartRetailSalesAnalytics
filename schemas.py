from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True

class SalesCreate(BaseModel):
    product_name: str
    category: str
    quantity: int
    unit_price: float

class SalesResponse(SalesCreate):
    id: int
    total_sales: float
    date: datetime

    class Config:
        from_attributes = True