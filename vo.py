from pydantic import BaseModel
from typing import Optional

# 数据模型
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class User(BaseModel):
    username: str

class UserInDB(User):
    password: str

class login(BaseModel):
    username: str
    password: str