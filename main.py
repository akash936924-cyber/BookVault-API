
# FastAPI framework import kar rahe hain
from fastapi import FastAPI

# Database model import kar rahe hain
import model

# Database engine import kar rahe hain
from database import engine


# FastAPI application create karna
app = FastAPI()


# Database ki saari defined tables create karna
# Agar table already exist karti hai toh dobara create nahi hogi
model.Base.metadata.create_all(bind=engine)


# Home route - GET API
@app.get("/")
def read_root():

    # API response return karega
    return {
        "message": "Welcome to FastAPI Backend!",
        "status": "Running Successfully"
    }


# Test route - GET API
@app.get("/test")
def test_api():

    return {
        "message": "API is working perfectly!"
    }

