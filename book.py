# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/first-endpoint")
# def first_api():
#     return {"message": "Hello Worlddd"}



from fastapi import FastAPI

app = FastAPI()

# Multiple books ka data store kar rahe hain
BOOKS = [
    {
        "title": "Title One",
        "author": "Author one",
        "category": "math"
    },
    {
        "title": "Title Two",
        "author": "Author two",
        "category": "science"
    },
    {
        "title": "Title Three",
        "author": "Author three",
        "category": "science"
    },
    {
        "title": "Title Four",
        "author": "Author one",
        "category": "math"
    },
    {
        "title": "Title Five",
        "author": "Author one",
        "category": "history"
    },
    {
        "title": "Title Six",
        "author": "Author three",
        "category": "math"
    }
]


# GET endpoint create kar rahe hain
@app.get("/first-endpoint")
def first_api():

    # Saari books ka data return kar rahe hain
    return BOOKS