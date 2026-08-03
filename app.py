from fastapi import FastAPI, Depends, Request, status
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import models
from database import engine, get_db

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Retail Sales Analytics")

# Mount Static files and Templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/")
def dashboard_home(request: Request, db: Session = Depends(get_db)):
    # Yahan hum dashboard ke liye metrics aur data fetch karenge
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "title": "Dashboard"
    })

@app.get("/products")
def products_page(request: Request, db: Session = Depends(get_db)):
    products = db.query(models.Product).all()
    return templates.TemplateResponse("products.html", {
        "request": request,
        "products": products,
        "title": "Products Management"
    })

from fastapi import FastAPI, Depends, Request, Form, status
from fastapi.responses import RedirectResponse
import pandas as pd
import io
from fastapi.responses import StreamingResponse

# (Pehle wala app setup code wahi rahega, neechay ye routes add karein)

@app.post("/products/add")
def add_product(
    name: str = Form(...),
    category: str = Form(...),
    price: float = Form(...),
    stock: int = Form(...),
    supplier: str = Form(...),
    db: Session = Depends(get_db)
):
    new_product = models.Product(
        name=name,
        category=category,
        price=price,
        stock=stock,
        supplier=supplier,
        rating=5.0
    )
    db.add(new_product)
    db.commit()
    return RedirectResponse(url="/products", status_code=status.HTTP_303_SEE_OTHER)

@app.get("/export/excel")
def export_excel(db: Session = Depends(get_db)):
    products = db.query(models.Product).all()
    data = [{
        "Name": p.name,
        "Category": p.category,
        "Price": p.price,
        "Stock": p.stock,
        "Supplier": p.supplier
    } for p in products]
    
    df = pd.DataFrame(data)
    stream = io.BytesIO()
    df.to_excel(stream, index=False)
    stream.seek(0)
    
    return StreamingResponse(
        stream,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=products_report.xlsx"}
    )
import numpy as np
from sklearn.linear_model import LinearRegression

@app.get("/forecast")
def forecast_page(request: Request, db: Session = Depends(get_db)):
    # Dummy historical sales data (Aap isay database sales se bhi connect kar sakte hain)
    # Days: 1 to 10, Sales: values
    X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)
    y = np.array([120, 135, 150, 145, 170, 185, 190, 210, 225, 240])

    # Train Linear Regression Model
    model = LinearRegression()
    model.fit(X, y)

    # Predict next 5 days
    future_days = np.array([11, 12, 13, 14, 15]).reshape(-1, 1)
    predictions = model.predict(future_days)

    historical_data = y.tolist()
    predicted_data = [round(val, 2) for val in predictions.tolist()]

    return templates.TemplateResponse("forecast.html", {
        "request": request,
        "title": "AI Sales Forecast",
        "historical_data": historical_data,
        "predicted_data": predicted_data
    })
@app.get("/settings")
def settings_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("setting.html", {
        "request": request,
        "title": "Settings"
    })

@app.get("/sales")
def sales_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("orders.html", {
        "request": request,
        "title": "Sales Management"
    })

@app.get("/analytics")
def analytics_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "title": "Analytics Dashboard"
    })

@app.get("/orders")
def orders_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("orders.html", {
        "request": request,
        "title": "Orders Management"
    })

@app.get("/reports")
def reports_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("reports.html", {
        "request": request,
        "title": "Reports & Downloads"
    })

@app.get("/profile")
def profile_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("profile.html", {
        "request": request,
        "title": "User Profile"
    })

@app.get("/logout")
def logout():
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)

@app.get("/customers")
def customers_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("customers.html", {
        "request": request,
        "title": "Customers Management"
    })
from fastapi.responses import FileResponse
import os

@app.get("/export/pdf")
def export_pdf():
    # Yahan hum ek sample PDF ya file generate kar sakte hain ya existing bhej sakte hain
    pdf_path = "sales_report.pdf"
    
    # Agar file mojood nahi hai toh aik dummy file create kar dein demo ke liye
    if not os.path.exists(pdf_path):
        with open(pdf_path, "w") as f:
            f.write("SmartRetail Sales Report - PDF Format\nGenerated successfully.")
            
    return FileResponse(pdf_path, media_type="application/pdf", filename="sales_report.pdf")