from fastapi import FastAPI

app = FastAPI()

products = {
    1: {"id": 1, "name": "Laptop"},
    2: {"id": 2, "name": "Phone"}
}

@app.get("/products/{product_id}")
def get_product(product_id: int):
    return products.get(product_id, {"error": "Product not found"})
