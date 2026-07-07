from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Product Inventory System")

# In-memory storage
products = []


# Pydantic Model
class Product(BaseModel):
    id: int
    name: str
    price: float
    quantity: int
    category: str

#----------
# CREATE
#----------


@app.post("/products")
def create_product(product: Product):

    for p in products:
        if p["id"] == product.id:
            return {"message": "Product ID already exists"}

    products.append(product.dict())

    return {
        "message": "Product added successfully",
        "product": product
    }

#----------
# READ ALL
#----------

@app.get("/products")
def get_all_products():
    return products

#-------------
# READ BY ID
#-------------

@app.get("/products/{product_id}")
def get_product(product_id: int):

    for product in products:
        if product["id"] == product_id:
            return product

    return {"message": "Product not found"}

#----------
# UPDATE
#----------

@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product):

    for index, product in enumerate(products):

        if product["id"] == product_id:

            products[index] = updated_product.dict()

            return {
                "message": "Product updated successfully",
                "product": updated_product
            }

    return {"message": "Product not found"}

#----------
# DELETE
#----------


@app.delete("/products/{product_id}")
def delete_product(product_id: int):

    for index, product in enumerate(products):

        if product["id"] == product_id:

            deleted_product = products.pop(index)

            return {
                "message": "Product deleted successfully",
                "product": deleted_product
            }

    return {"message": "Product not found"}