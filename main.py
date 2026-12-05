# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/users")
# async def root():
#     return {"message": "Hello World"}

# @app.get("/users/foo")
# async def root():
#     return {"message": "Hello World"}

# @app.get("/users/{user_id}")
# def get_user(user_id):
#     return {"user_id": user_id}

# @app.get("/users/{username}")
# def get_user(username: str):
#     return {"username": username}

# @app.get("/users/{user_id}/posts/{post_id}")
# async def get_user_posts(user_id: int, post_id: int):
#     if post_id <= user_id:
#         return {"user_id": user_id, "post_id": post_id, "title": f"Post {post_id}"}
#     return {"message": "Post not found"}

# @app.get("/prices/{price}")
# def get_price_info(price: float):
#     return {"price": price, "currency": "USD"}

# @app.get("/user/{user_id}")
# async def get_user(user_id: str):
#     """Get user information by ID."""
#     return {
#         "user_id": user_id,
#         "message": f"Hello user {user_id}!"}
    
# @app.get("/products/{product_id}")
# async def get_product(product_id: int):
#     """Get product details by ID."""
#     return {
#         "product_id": product_id,
#         "name": f"Product #{product_id}",
#         "available": True
#     }

# @app.get("/users/{user_id}/orders/{order_id}")
# async def get_user_order(user_id : int,order_id:int):
#     """ Get order details for a specific user by order ID."""
#     return {
#         "user_id": user_id,
#         "order_id": order_id,
#         "status": "shipped",
#         "items": [
#             {"item_id": 1, "name": "Item 1", "quantity": 2},
#             {"item_id": 2, "name": "Item 2", "quantity": 1}
#         ],
#         "total": 59.99,
#         "currency": "USD",}

# fake_items_db = [{"item_name": "Foo"}, 
#                  {"item_name": "Bar"}, 
#                  {"item_name": "Bar"}, 
#                  {"item_name": "Baz"}]

# @app.get("/items/")
# def read_items(skip: int = 0, limit: int = 10):
#     return fake_items_db[skip : skip + limit]

# @app.get("/items/{item_id}")
# def read_item(item_id: str, q: str | None = None):
#     if q:
#         return {"item_id": item_id, "q": q}
#     return {"item_id": item_id}

# @app.get("/items/")
# def read_items(skip: int = 0, limit: int = 10, active: bool = True):
#     return {
#         "skip": skip,      # Converted to int
#         "limit": limit,    # Converted to int  
#         "active": active   # Converted to bool
#     }

# fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

# @app.get("/items/")
# def read_items(skip: int = 0, limit: int = 10):
#     return fake_items_db[skip : skip + limit]

# @app.get("/items/{item_id}")
# def read_item(item_id: str, q: str | None = None):
#     if q:
#         return {"item_id": item_id, "q": q}
#     return {"item_id": item_id}

# @app.get("/users/")
# def read_users(skip: int = 0, limit: int = 10, active: bool = True):
#     # In a real app, you'd filter from a database
#     return {
#         "skip": skip,
#         "limit": limit, 
#         "active_only": active,
#         "message": f"Showing {limit} users, skipping {skip}, active: {active}"
#     }

# @app.get("/search/")
# def search_items(query: str):  # Required - no default value
#     return {"query": query, "results": [query + "1", query + "2", query + "3"]}

# @app.get("/products/")
# def get_products(
#     category: str = "all",
#     min_price: float = 0.0,
#     max_price: float = 1000.0,
#     in_stock: bool = True
# ):
#     return {
#         "category": category,
#         "price_range": [min_price, max_price],
#         "in_stock_only": in_stock
#     }

from typing import Annotated
from fastapi import FastAPI, Query

app = FastAPI()

# @app.get("/items/")
# def read_items(tags: Annotated[list[str], Query()] = []):
#     return {"tags": tags}

# @app.get("/items/{item_id}")
# def read_item(item_id: str, q: str | None = None):
#     pass

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/users")
# async def root():
#     return {"message": "Hello World"}

# @app.get("/users/foo")
# async def root():
#     return {"message": "Hello World"}

# @app.get("/users/{user_id}")
# def get_user(user_id):
#     return {"user_id": user_id}

# @app.get("/users/{username}")
# def get_user(username: str):
#     return {"username": username}

# @app.get("/users/{user_id}/posts/{post_id}")
# async def get_user_posts(user_id: int, post_id: int):
#     if post_id <= user_id:
#         return {"user_id": user_id, "post_id": post_id, "title": f"Post {post_id}"}
#     return {"message": "Post not found"}

# @app.get("/prices/{price}")
# def get_price_info(price: float):
#     return {"price": price, "currency": "USD"}

# @app.get("/user/{user_id}")
# async def get_user(user_id: str):
#     """Get user information by ID."""
#     return {
#         "user_id": user_id,
#         "message": f"Hello user {user_id}!"}
    
# @app.get("/products/{product_id}")
# async def get_product(product_id: int):
#     """Get product details by ID."""
#     return {
#         "product_id": product_id,
#         "name": f"Product #{product_id}",
#         "available": True
#     }

# @app.get("/users/{user_id}/orders/{order_id}")
# async def get_user_order(user_id : int,order_id:int):
#     """ Get order details for a specific user by order ID."""
#     return {
#         "user_id": user_id,
#         "order_id": order_id,
#         "status": "shipped",
#         "items": [
#             {"item_id": 1, "name": "Item 1", "quantity": 2},
#             {"item_id": 2, "name": "Item 2", "quantity": 1}
#         ],
#         "total": 59.99,
#         "currency": "USD",}

# fake_items_db = [{"item_name": "Foo"}, 
#                  {"item_name": "Bar"}, 
#                  {"item_name": "Bar"}, 
#                  {"item_name": "Baz"}]

# @app.get("/items/")
# def read_items(skip: int = 0, limit: int = 10):
#     return fake_items_db[skip : skip + limit]

# @app.get("/items/{item_id}")
# def read_item(item_id: str, q: str | None = None):
#     if q:
#         return {"item_id": item_id, "q": q}
#     return {"item_id": item_id}

# @app.get("/items/")
# def read_items(skip: int = 0, limit: int = 10, active: bool = True):
#     return {
#         "skip": skip,      # Converted to int
#         "limit": limit,    # Converted to int  
#         "active": active   # Converted to bool
#     }

# fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

# @app.get("/items/")
# def read_items(skip: int = 0, limit: int = 10):
#     return fake_items_db[skip : skip + limit]

# @app.get("/items/{item_id}")
# def read_item(item_id: str, q: str | None = None):
#     if q:
#         return {"item_id": item_id, "q": q}
#     return {"item_id": item_id}

# @app.get("/users/")
# def read_users(skip: int = 0, limit: int = 10, active: bool = True):
#     # In a real app, you'd filter from a database
#     return {
#         "skip": skip,
#         "limit": limit, 
#         "active_only": active,
#         "message": f"Showing {limit} users, skipping {skip}, active: {active}"
#     }

# @app.get("/search/")
# def search_items(query: str):  # Required - no default value
#     return {"query": query, "results": [query + "1", query + "2", query + "3"]}

# @app.get("/products/")
# def get_products(
#     category: str = "all",
#     min_price: float = 0.0,
#     max_price: float = 1000.0,
#     in_stock: bool = True
# ):
#     return {
#         "category": category,
#         "price_range": [min_price, max_price],
#         "in_stock_only": in_stock
#     }

from typing import Annotated
from fastapi import FastAPI, Query

app = FastAPI()

# @app.get("/items/")
# def read_items(tags: Annotated[list[str], Query()] = []):
#     return {"tags": tags}

# @app.get("/items/{item_id}")
# def read_item(item_id: str, q: str | None = None):
#     pass
