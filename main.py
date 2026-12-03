from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
async def root():
    return {"message": "Hello World"}

@app.get("/users/foo")
async def root():
    return {"message": "Hello World"}

@app.get("/users/{user_id}")
def get_user(user_id):
    return {"user_id": user_id}

@app.get("/users/{username}")
def get_user(username: str):
    return {"username": username}

@app.get("/users/{user_id}/posts/{post_id}")
async def get_user_posts(user_id: int, post_id: int):
    if post_id <= user_id:
        return {"user_id": user_id, "post_id": post_id, "title": f"Post {post_id}"}
    return {"message": "Post not found"}

@app.get("/prices/{price}")
def get_price_info(price: float):
    return {"price": price, "currency": "USD"}

@app.get("/user/{user_id}")
async def get_user(user_id: str):
    """Get user information by ID."""
    return {
        "user_id": user_id,
        "message": f"Hello user {user_id}!"}
    
@app.get("/products/{product_id}")
async def get_product(product_id: int):
    """Get product details by ID."""
    return {
        "product_id": product_id,
        "name": f"Product #{product_id}",
        "available": True
    }

@app.get("/users/{user_id}/orders/{order_id}")
async def get_user_order(user_id : int,order_id:int):
    """ Get order details for a specific user by order ID."""
    return {
        "user_id": user_id,
        "order_id": order_id,
        "status": "shipped",
        "items": [
            {"item_id": 1, "name": "Item 1", "quantity": 2},
            {"item_id": 2, "name": "Item 2", "quantity": 1}
        ],
        "total": 59.99,
        "currency": "USD",
        
    }