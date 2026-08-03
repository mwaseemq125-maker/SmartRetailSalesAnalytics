import numpy as np
from sklearn.linear_model import LinearRegression
import joblib

def train_sales_forecast_model():
    X = np.array([[1], [2], [3], [4], [5], [6], [7]])
    y = np.array([120, 150, 170, 200, 250, 300, 350])
    
    model = LinearRegression()
    model.fit(X, y)
    
    joblib.dump(model, "sales_model.pkl")
    print("Model trained and saved successfully!")

if __name__ == "__main__":
    train_sales_forecast_model()