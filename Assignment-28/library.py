
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Library API")


books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John Smith",
        "available": True
    },
    {
        "id": 2,
        "title": "Learning SQL",
        "author": "David Miller",
        "available": False
    },
    {
        "id": 3,
        "title": "FastAPI Guide",
        "author": "Sarah Wilson",
        "available": True
    }
]


class BookCreate(BaseModel):
    title: str
    author: str
    available: bool = True


@app.get("/books")
def get_books(available: bool = None):
    if available is None:
        return books

    result = []

    for book in books:
        if book["available"] == available:
            result.append(book)

    return result


@app.get("/books/stats")
def get_book_stats():
    total = len(books)
    available_count = 0

    for book in books:
        if book["available"]:
            available_count += 1

    return {
        "total": total,
        "available": available_count
    }


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


@app.post("/books", status_code=201)
def create_book(book: BookCreate):
    for existing_book in books:
        if existing_book["title"].lower() == book.title.lower():
            raise HTTPException(
                status_code=400,
                detail="Book title already exists"
            )

    new_id = max(item["id"] for item in books) + 1

    new_book = {
        "id": new_id,
        "title": book.title,
        "author": book.author,
        "available": book.available
    }

    books.append(new_book)

    return new_book
