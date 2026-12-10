from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

# About route
@app.get("/about")
def about():
    return {"message": "This is about page"}

# Users route
@app.get("/users")
def users():
    return {
        "users": ["Pradeep", "Sailu"]
    }
