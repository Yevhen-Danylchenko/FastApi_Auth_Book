from pydantic import BaseModel
from typing import Optional


class RegisterReq(BaseModel):
    username: str
    password: str
    role: Optional[str] = "user"


class TokenPairReq(BaseModel):
    accessToken: str
    refreshToken: str
    typeToken: str = "bearer"


class AccessTokenReq(BaseModel):
    accessToken: str
    typeToken: str = "bearer"


class RefreshTokenReq(BaseModel):
    refreshToken: str

class TokenData(BaseModel):
    username: str
    role: str

class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

