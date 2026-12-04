# blog_api_with_fast_api

Welcome to the Blog API tutorial! In this lesson, you'll master Pydantic models - the foundation of data validation and serialization in FastAPI.

# First Steps

# Create the simplest possible FastAPI file

# Step 1: Import FastAPI

# TODO: Import FastAPI from fastapi

# Step 2: Create a FastAPI instance

# TODO: Create an instance of FastAPI and assign it to a variable called 'app'

# Hint: app = FastAPI()

# Step 3: Create a path operation

# TODO: Use the @app.get("/") decorator to create a path operation for the root path

# TODO: Define an async function below the decorator that returns {"message": "Hello World"}

# Hint: async def root():

# Path Parameters

# Learn to create dynamic URLs that capture values from the URL path

from fastapi import FastAPI

app = FastAPI()

# TODO: Create a GET endpoint at "/items/{item_id}"

# The function should:

# - Accept item_id as a parameter (no type hint initially)

# - Return {"item_id": item_id}

# Hint: @app.get("/items/{item_id}")

# TODO: Create a GET endpoint at "/items/{item_id}/typed"

# The function should:

# - Accept item_id as an integer (use type hint: item_id: int)

# - Return {"item_id": item_id}

# This demonstrates automatic type conversion!

# TODO: Create a GET endpoint at "/users/me"

# The function should:

# - Take no parameters

# - Return {"user_id": "the current user"}

# This must come BEFORE the variable path!

# TODO: Create a GET endpoint at "/users/{user_id}"

# The function should:

# - Accept user_id as a string parameter

# - Return {"user_id": user_id}

Test it:

Visit /products/42 → {"product_id": 42, "name": "Product #42", "available": true}
Visit /products/abc → Validation error (not a number)
Example 3: Multiple Path Parameters
@app.get("/users/{user_id}/posts/{post_id}")
async def get_user_post(user_id: str, post_id: int):
"""Get a specific post from a specific user."""
return {
"user_id": user_id,
"post_id": post_id,
"title": f"Post {post_id} by {user_id}"
}
Test it:

Visit /users/alice/posts/5 → Gets post 5 from user alice
✨ Best Practices

1. Use Descriptive Names

# ✅ Good - clear and descriptive

@app.get("/users/{user_id}")
def get_user(user_id: str):
pass

# ❌ Avoid - unclear abbreviations

@app.get("/users/{uid}")
def get_user(uid: str):
pass 2. Add Type Hints

# ✅ Good - automatic validation

@app.get("/items/{item_id}")
def get_item(item_id: int):
pass

# ❌ Missing - no validation

@app.get("/items/{item_id}")
def get_item(item_id):
pass 3. Use Docstrings

# ✅ Good - clear documentation

@app.get("/products/{product_id}")
async def get_product(product_id: int):
"""Get product details by ID."""
return {"product_id": product_id}
🚫 Common Beginner Mistakes
Mistake 1: Mismatched Parameter Names

# ❌ Wrong - names don't match

@app.get("/users/{user_id}")
def get_user(id): # Should be 'user_id'
return {"id": id}
Mistake 2: Forgetting Type Hints

# ❌ Wrong - no validation

@app.get("/items/{item_id}")
def get_item(item_id): # Should be 'item_id: int'
return {"item_id": item_id}
Mistake 3: Wrong Bracket Style

# ❌ Wrong - using square brackets

@app.get("/users/[user_id]") # Should be {user_id}

# ❌ Wrong - using parentheses

@app.get("/users/(user_id)") #

# Query Parameters - Following the Official FastAPI Tutorial

# Learn how to handle optional parameters in URLs

from fastapi import FastAPI
app = FastAPI()
fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

# Step 1: Create an endpoint with query parameters

# TODO: Create a GET endpoint at "/items/"

# TODO: Add function parameters: skip: int = 0, limit: int = 10

# TODO: Return the slice fake_items_db[skip : skip + limit]

# Hint: Function parameters become query parameters automatically!

# Step 2: Combine path and query parameters (from official tutorial)

# TODO: Create a GET endpoint at "/items/{item_id}"

# TODO: Add path parameter: item_id

# TODO: Add query parameter: q: str | None = None

# TODO: Return {"item_id": item_id, "q": q} when q was given,

# and {"item_id": item_id} when it was not

# Hint: Mix path parameters {item_id} with query parameters q

---

# Request Body - Following the Official FastAPI Tutorial

# Learn how to handle POST requests with data in the request body

from fastapi import FastAPI

# TODO: Import BaseModel from pydantic

app = FastAPI()

# Step 1: Create a Pydantic model (from official tutorial)

# TODO: Create a class called 'Item' that inherits from BaseModel

# TODO: Add these fields:

# - name: str

# - description: str | None = None

# - price: float

# - tax: float | None = None

# Step 2: Use the model in a POST endpoint

# TODO: Create a POST endpoint at "/items/"

# TODO: Add parameter: item: Item

# TODO: Return the item (FastAPI will serialize it automatically)

# Step 3: Use the model with additional data

# TODO: Create a POST endpoint at "/items/{item_id}"

# TODO: Add path parameter: item_id: int

# TODO: Add body parameter: item: Item

# TODO: Return: {"item_id": item_id, \*\*item.model_dump()}
