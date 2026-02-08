from datetime import datetime, timedelta
from typing import Dict
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt, JWTError

from models import TokenData

security_key = "qwerty123"
algorithm = "HS256"

access_token_time_min = 15

auth_scheme = OAuth2PasswordBearer(tokenUrl="/login")


def create_access_token(username: str, role: str) -> str:
    access_token_expires = datetime.now() + timedelta(minutes=access_token_time_min)

    jwt_payload = {
        "username": username,
        "role": role,
        "exp": access_token_expires,
    }

    return jwt.encode(jwt_payload, security_key, algorithm=algorithm)

def get_current_user(token: str = Depends(auth_scheme)) -> TokenData:
    try:
        payload = jwt.decode(token, security_key, algorithms=[algorithm])
        return TokenData(username=payload["username"], role=payload["role"])
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )



# print(create_access_token(username="admin"))
