from fastapi import FastAPI, Request
from mockData import products
from dtos import ProductDto

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/products")
def get_products():
    return products

# path params
@app.get("/products/{product_id}")
# @app.get("/products/{product_id}/{price}")
def get_product(product_id: int):
    # return {"id": product_id}
    # return next((product for product in products if product["id"] == product_id), {"error": "Product not found"})
    for product in products:
        if product["id"] == product_id:
            return product  
    return {"error": "Product not found"}

# query params
@app.get("/greet")
def greet(name:str,age:int):
    return f"Hello {name}, your age is {age}"

# query params Multiple
@app.get("/greets")
def greet(request: Request):
    print(request.query_params)
    query_params= dict(request.query_params)
    print(query_params)
    return f"Hello {query_params.get('name')}, your age is {query_params.get('age')}"

@app.post("/create_product")
def create_product(product: ProductDto):
    # print(product)
    productObj = product.model_dump()
    print(productObj)
    # products.append(productObj)
    return {"message": "Product created successfully"}

#update product
@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductDto):
    productObj = product.model_dump()
    for i, p in enumerate(products):
        if p.get("id") == product_id:
            products[i] = productObj
            return {"message": "Product updated successfully"}
    return {"error": "Product not found"}

#delete product
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for i, p in enumerate(products):
        if p.get("id") == product_id:
            popped_product = products.pop(i)
            return {"message": "Product deleted successfully", "deleted_product": popped_product}
    return {"error": "Product not found"}