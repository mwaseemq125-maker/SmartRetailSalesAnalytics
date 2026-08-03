# 🛒 Smart Retail Sales Analytics

A modern **Retail Management & Sales Analytics System** built with **FastAPI**, **SQLAlchemy**, **Jinja2 Templates**, and **SQLite**. The application provides an interactive dashboard, product management, AI-based sales forecasting, report exporting, and customer management in a professional web interface.

---

# 📌 Features

* 📊 Interactive Dashboard
* 📦 Product Management
* 👥 Customer Management
* 🛍️ Order & Sales Management
* 📈 AI Sales Forecast (Linear Regression)
* 📑 Analytics Dashboard
* 📄 Export Reports to Excel
* 📄 Export Reports to PDF
* 👤 User Profile
* ⚙️ Settings Page
* 🚪 Logout Functionality

---

# 🛠️ Technologies Used

* Python 3.x
* FastAPI
* SQLAlchemy
* SQLite
* Jinja2 Templates
* HTML5
* CSS3
* Bootstrap 5
* Pandas
* NumPy
* Scikit-learn
* OpenPyXL

---

# 📁 Project Structure

```text
SmartRetailSalesAnalytics/
│
├── app.py
├── database.py
├── models.py
├── requirements.txt
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├── dashboard.html
│   ├── products.html
│   ├── customers.html
│   ├── orders.html
│   ├── reports.html
│   ├── forecast.html
│   ├── profile.html
│   └── setting.html
│
└── README.md
```

---

# 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/SmartRetailSalesAnalytics.git
```

---

### 2. Open Project

```bash
cd SmartRetailSalesAnalytics
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run the Application

```bash
uvicorn app:app --reload
```

---

### 5. Open Browser

```
http://127.0.0.1:8000
```

---

# 📊 Modules

## Dashboard

Displays overall business insights and quick statistics.

## Products

* Add Products
* View Products
* Manage Inventory

## Customers

Manage customer information and records.

## Orders

Track orders and sales activities.

## Reports

Generate and download business reports.

## Analytics

View sales analytics and business performance.

## AI Sales Forecast

Uses **Linear Regression** to predict future sales based on historical data.

## Settings

Application settings page.

## Profile

User profile information.

---

# 📤 Export Features

### Excel Export

Downloads product data as an Excel file.

**Route**

```
/export/excel
```

### PDF Export

Downloads a PDF sales report.

**Route**

```
/export/pdf
```

---

# 🤖 Machine Learning

This project includes a basic **Sales Forecasting Model** built using **Linear Regression** from Scikit-learn.

### Workflow

* Historical sales data
* Model training
* Future sales prediction
* Forecast visualization

---

# 🗄️ Database

The application uses **SQLite** with **SQLAlchemy ORM**.

Example Product Fields:

* Product Name
* Category
* Price
* Stock
* Supplier
* Rating

---

# 📌 Future Improvements

* User Authentication
* Role-Based Access Control
* Sales Charts (Chart.js)
* Customer Purchase History
* Inventory Alerts
* Search & Filters
* Pagination
* REST API Documentation
* Email Notifications
* Dark Mode
* Monthly Sales Dashboard
* Export Charts as PDF
* Real Database Sales Forecasting
* AI Demand Prediction

---

# 📷 Screenshots

Add screenshots here after completing the project.

Example:

* Dashboard
* Products Page
* Customers Page
* Reports
* Forecast Page

---

# 👨‍💻 Developed By

**Farmeen Qureshi**

FastAPI | Python | SQLAlchemy | Machine Learning | Data Analytics

---

# 📄 License

This project is developed for educational and learning purposes.
