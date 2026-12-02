from fastapi import FastAPI, HTTPException
from typing import Dict

app = FastAPI(
    title="Book Directory API",
    description="A simple API for viewing information about books.",
    version="1.0.0",
)

# Sample book data
books: Dict[str, dict] = {
    "things-fall-apart": {
        "title": "Things Fall Apart",
        "author": "Chinua Achebe",
        "publication_year": 1958,
    },
    "half-of-a-yellow-sun": {
        "title": "Half of a Yellow Sun",
        "author": "Chimamanda Ngozi Adichie",
        "publication_year": 2006,
    },
    "the-alchemist": {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "publication_year": 1988,
    },
}


@app.get("/")
def home():
    return {"message": "Welcome to the Book Directory API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/books")
def get_books():
    return {"books": list(books.values())}


@app.get("/books/{book_title}")
def get_book(book_title: str):
    # Make lookup case-insensitive and allow spaces or hyphens in the URL.
    normalized_title = book_title.strip().lower().replace(" ", "-")

    for book_key, book_info in books.items():
        if normalized_title == book_key or normalized_title == book_info["title"].lower():
            return book_info

    raise HTTPException(
        status_code=404,
        detail=f"Book '{book_title}' was not found.",
    )
