import hashlib
from typing import Optional, Dict, List, Any
from passlib.context import CryptContext
from typing_extensions import deprecated
from models import Book


helper_for_pass = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

locally_users_db : List[Dict[str, Any]] = []

locally_user_id = 1

books_db: List[Book] = []
book_id_counter = 1


def has_user_password(password: str) -> str:
    return helper_for_pass.hash(password)

def verify_user_password(password: str, hashed_password: str) -> bool:
    return helper_for_pass.verify(password, hashed_password)

def create_user(username:str,password:str,role:str):
    global locally_user_id

    user = {
        "id": locally_user_id,
        "username": username,
        "password": has_user_password(password),
        "role": role
    }

    locally_users_db.append(user)
    locally_user_id+=1
    return user




# print(has_user_password("hello"))
# print(verify_user_password("hello", has_user_password("hello")))
