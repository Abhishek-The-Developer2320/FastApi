from typing import Optional
from fastapi import FastAPI , Body ,Path,Query,HTTPExeption

from pydantic import BaseModel,Field

app=FastAPI()

class Book:
    def __init__(self, id: int, title: str, author: str, description: str, rating: int):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating

class BookRequest(BaseModel):
    id: int
    title: str
    author: str
    description: str
    rating: int


class BookRequest1(BaseModel): 
    id: Optional[int]=None
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=6)

    model_config= {
        "json_schema_extra": {
            "example": {
                "title":"A new book",
                "author":"coding withruby",
                "description":"Anew description of a book",
                "rating":5
            }
        }
    }


books=[
    Book(1,'Welcome','Jose','Best',2)
]


@app.get("/")
async def home():
    return books

@app.get("/books")
async def read_book_by_rating(book_rating:int=Path(gl=0)):
    books_to_return =[]
    for book in books:
        if book.rating==book_rating:
            books_to_return.append(book)
    return books_to_return

@app.post("/create-book")
async def create_book(book_request:BookRequest1):
    new_book=Book(**book_request.dict())
    print(type(book_request))
    books.append(find_book_id(new_book))

def find_book_id(book:Book):
    if len(books)>0:
        book.id=books[-1].id+1
    else:
        book.id=1
    return book
