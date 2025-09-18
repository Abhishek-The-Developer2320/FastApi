from fastapi import FastAPI,Body


books=[
    {'Title':1,'Author':'Jose','category':'science'},
       {"Title":2,"Author":"Cena","category":"history"}
]

app= FastAPI()
@app.get("/")
async def first_api():
    return books


@app.get("/books")
async def read_all_books():
    return books


# @app.get("/books/{dynamic_param}")
# async def read_all_books(dynamic_param):
#     return {'dynamic_param':dynamic_param}


# @app.get("/books/mybook")
# async def read_all_books():
#     return {'book_title':'My Favorite Book'}

@app.get("/books/{book_title}")
async def read_book(book_title:int):
    for book in books:
        if book.get('Title')==book_title:
            return book
        

@app.get("/book")
async def read_category_by_query(category:str):
    books_to_return=[]
    for book in books:
        if book.get('Author').casefold()==category.casefold():
            books_to_return.append(book)
    return books_to_return

@app.get("/fetch_book{author_book}")
async def fetch(author:str):
    fetch_books=[]
    for book in books:
        if book.get('Author')==author:
            fetch_books.append(book)
    return fetch_books


@app.post("/books/create_book")
async def create_book(new_book=Body()):
    books.append(new_book)


# @app.put("/books/update_book")
# async def update_book(updated_book=Body()):
#     for i in range(len(books)):
#         if books[i]["Title"]==updated_book.get('Title'):
#             books[i]=update_book
@app.put("/books/update_book")
def update_book(updated_book=Body()):
    for i in range(len(books)):
        if books[i].get('Title') == updated_book.get("Title"):
            books[i] = updated_book
    #         return {"message": "Book updated", "book": updated_book}
    # return {"message": "Book not found"}

@app.delete("/books/delete_book/{book_title}")
async def update_book(book_title:int):
    for i in range(len(books)):
        if books[i].get("Title")==book_title:
            books.pop(i)
            break

