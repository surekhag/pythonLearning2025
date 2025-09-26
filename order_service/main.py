from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI()

orders = []

USER_SERVICE_URL = "http://localhost:8001/users/"
PRODUCT_SERVICE_URL = "http://localhost:8002/products/"

@app.post("/orders/")
def create_order(user_id: int, product_id: int):
    user = httpx.get(f"{USER_SERVICE_URL}{user_id}").json()
    product = httpx.get(f"{PRODUCT_SERVICE_URL}{product_id}").json()
    if "error" in user:
        raise HTTPException(status_code=404, detail="User not found")
    if "error" in product:
        raise HTTPException(status_code=404, detail="Product not found")
    order = {"user": user, "product": product}
    orders.append(order)
    return order

@app.get("/orders/")
def list_orders():
    return orders
