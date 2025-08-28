from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Sample database to simulate the relationship between customers and products
customer_products_db = {
    1: [101, 102, 103],
    2: [104, 105],
    3: [106, 107, 108, 109]
}

class CustomerRequest(BaseModel):
    customer_id: int

@app.post("/get_products")
async def get_products(customer_request: CustomerRequest):
    customer_id = customer_request.customer_id
    products = customer_products_db.get(customer_id, [])
    return {"customer_id": customer_id, "product_ids": products}
