from fastapi import FastAPI
from models import Product

app = FastAPI()
@app.get("/")
def greet():
    return("Hello, World!")

Product = [
    Product(1, "Phone", "budget phone", 99.1, 10),
    Product(2, "Laptop", "gaming laptop", 1299.2, 5),
    Product(3, "Headphones", "noise cancelling", 199.3, 15)
]

@app.get("/products")
def get_all_products():
    return Product