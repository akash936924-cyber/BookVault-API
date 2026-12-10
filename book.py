# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/first-endpoint")
# def first_api():
#     return {"message": "Hello Worlddd"}



# from fastapi import FastAPI

# app = FastAPI()

# # Multiple books ka data store kar rahe hain
# BOOKS = [
#     {
#         "title": "Title One",
#         "author": "Author one",
#         "category": "math"
#     },
#     {
#         "title": "Title Two",
#         "author": "Author two",
#         "category": "science"
#     },
#     {
#         "title": "Title Three",
#         "author": "Author three",
#         "category": "science"
#     },
#     {
#         "title": "Title Four",
#         "author": "Author one",
#         "category": "math"
#     },
#     {
#         "title": "Title Five",
#         "author": "Author one",
#         "category": "history"
#     },
#     {
#         "title": "Title Six",
#         "author": "Author three",
#         "category": "math"
#     }
# ]


# # # GET endpoint create kar rahe hain
# # @app.get("/first-endpoint")
# # def first_api():

# #     # Saari books ka data return kar rahe hain
# #     return BOOKS



# Topic Name: Path Parameters in FastAPI

# from fastapi import FastAPI

# app = FastAPI()

# Path parameter: book_id
# @app.get("/books/{book_id}")
# def get_book(book_id: int):

#     return {
#         "book_id": book_id,
#         "message": "Book found successfully"
#     }



# http://127.0.0.1:8000/books/1

# {
#   "book_id": 1,
#   "message": "Book found successfully"
# }



# http://127.0.0.1:8000/books/5
# {
#   "book_id": 5,
#   "message": "Book found successfully"
# }


# /students/101
# {
#     "student_id": 101,
#     "message": "Student found"
# }










# from fastapi import FastAPI

# app = FastAPI()

# BOOKS = [
#     {"title": "Book One", "category": "math"},
#     {"title": "Book Two", "category": "science"},
#     {"title": "Book Three", "category": "math"},
#     {"title": "Book Four", "category": "history"}
# ]


# # Query Parameter: category
# @app.get("/books/")
# def get_books(category: str):
#     return [
#         book for book in BOOKS
#         if book["category"] == category
#     ]












# 1. POST Request kya hoti hai?
# POST request ka use server par naya data create/add karne ke liye hota hai.

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# # Book ka data structure define karna
# class Book(BaseModel):
#     title: str
#     author: str
#     category: str


# # POST endpoint
# @app.post("/books/")
# def create_book(book: Book):

#     return {
#         "message": "Book created successfully",
#         "book": book
#     }








# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()


# # Customer ke order ka structure
# class FoodOrder(BaseModel):
#     customer_name: str
#     food_name: str
#     quantity: int
#     address: str


# # POST API - Naya order place karna
# @app.post("/orders/")
# def create_order(order: FoodOrder):

#     return {
#         "message": "Your order has been placed successfully!",
#         "order_details": order,
#         "status": "Preparing"
#     }







# Maan lo customer ne food order kiya tha:
# - Food: Paneer Butter Masala
# - Quantity: 2
# - Address: Ghaziabad
# Ab customer apna address change karke Noida karna chahta hai.

# Is situation mein hum PUT API use karenge.
# update krne ke lie use kiya jata hai 
# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()


# # Order ka structure
# class FoodOrder(BaseModel):
#     customer_name: str
#     food_name: str
#     quantity: int
#     address: str


# # PUT API - Existing order update karna
# @app.put("/orders/{order_id}")
# def update_order(order_id: int, order: FoodOrder):

#     return {
#         "message": "Order updated successfully!",
#         "order_id": order_id,
#         "updated_order": order
#     }
















# delete dtaa ke liye use kia jata hai
from fastapi import FastAPI

app = FastAPI()


# DELETE API - Existing order delete karna
@app.delete("/orders/{order_id}")
def delete_order(order_id: int):

    return {
        "message": "Order deleted successfully!",
        "deleted_order_id": order_id
    }