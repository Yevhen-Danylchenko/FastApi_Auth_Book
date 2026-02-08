from typing import Dict, Any
import fastapi

from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from typing import Optional, Dict, List, Any

from auth import create_access_token, get_current_user
from models import RegisterReq, TokenData, Book
from users import has_user_password, helper_for_pass

myapp = FastAPI()

local_db_user: Dict[str, Dict] = {}
books_db: List[Book] = []


@myapp.post("/register")
def register_user(user: RegisterReq):
    if user.username in local_db_user:
        raise HTTPException(
            status_code=400,
        )

    ha_passwork = has_user_password(user.password)

    local_db_user[user.username] = {
        "username": user.username,
        "password": ha_passwork,
        "role": user.role
    }

    return {"message:": "User was registered successfully!"}


@myapp.post("/login")
def login_user(data: OAuth2PasswordRequestForm = Depends()):
    user = local_db_user.get(data.username)

    if not user:
        raise HTTPException(
            status_code=400,
            detail="Incorrect username or password"
        )

    if not helper_for_pass.verify(data.password, user["password"]):
        raise HTTPException(
            status_code=400,
            detail="Incorrect username or password"
        )
    access_token = create_access_token(user["username"])

    return {"access_token": access_token,
            "token_type": "bearer"}


@myapp.post("/profile")
def profile(user: RegisterReq = Depends()):
    return {
        "message": "Access ok",
        "user": user
    }

@myapp.get("/books")
def get_books(current_user: TokenData = Depends(get_current_user)):
    return books_db

@myapp.post("/books")
def add_book(book: Book, current_user: TokenData = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not enough permissions")
    global book_id_counter
    book.id = book_id_counter
    book_id_counter += 1
    books_db.append(book)
    return {"message": "Book added successfully", "book": book}

@myapp.delete("/books/{book_id}")
def delete_book(book_id: int, current_user: TokenData = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not enough permissions")
    for book in books_db:
        if book.id == book_id:
            books_db.remove(book)
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=404, detail="Book not found")

