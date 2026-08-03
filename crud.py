from sqlalchemy.orm import Session
import models, schemas
from auth import get_password_hash

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        username=user.username, 
        email=user.email, 
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_sales(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.SalesData).offset(skip).limit(limit).all()

def create_sales(db: Session, sales: schemas.SalesCreate):
    total = sales.quantity * sales.unit_price
    db_sales = models.SalesData(
        product_name=sales.product_name,
        category=sales.category,
        quantity=sales.quantity,
        unit_price=sales.unit_price,
        total_sales=total
    )
    db.add(db_sales)
    db.commit()
    db.refresh(db_sales)
    return db_sales