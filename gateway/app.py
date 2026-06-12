from fastapi import FastAPI
import requests

app = FastAPI()

# USER_URL = "http://localhost:8000/users"
# ORDER_URL = "http://localhost:8001/orders"
# PAYMENT_URL = "http://localhost:8004/payments"

USER_URL = "http://user-service:8000/users"
ORDER_URL = "http://order-service:8000/orders"
PAYMENT_URL = "http://payment-service:8000/payments"

@app.get("/")
def home():
    return {
        "service":"gateway"
    }

@app.get("/dashboard")
def dashboard():

    users = requests.get(USER_URL).json()

    orders = requests.get(ORDER_URL).json()

    payments = requests.get(PAYMENT_URL).json()

    return {
        "users": users,
        "orders": orders,
        "payments": payments
    }