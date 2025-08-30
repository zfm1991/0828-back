from fastapi import APIRouter,Depends,HTTPException,status
from typing import Optional
from pydantic import BaseModel
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel
from datetime import datetime, timedelta
from typing import Optional, Dict
from vo import Token,TokenData,User,UserInDB,login
from serivce import verify_password,get_user,authenticate_user,create_access_token,get_current_user



SECRET_KEY = "your-secret-key-keep-it-safe-1234567890abcdef"  # 生产环境需更换
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# 创建认证路由实例
router = APIRouter()

# 用户数据库
users_db= {
    "test": {
        "username": "test",
        "password": "$2b$12$pFTHBQ.I3CZpK1MBcIlx6.Oz6kPzZqPKZ8n9AKCDjoc1BFrZ573ke",  # 123456加密后
    }
}


@router.post("/login", response_model=Token, summary="用户登录")
async def login_for_access_token(form_data: login ):
    """
    用户登录接口

    - 用户名: test
    - 密码: 123456
    - 返回JWT令牌用于后续接口访问
    """
    print(form_data,'`1212`')
    user = authenticate_user(users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码不正确",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/hello", summary="受保护的HelloWorld接口")
async def read_hello_world(current_user: User = Depends(get_current_user)):
    """
    受保护的HelloWorld接口

    - 需要先通过/auth/login获取令牌
    - 请求头需包含: Authorization: Bearer {token}
    """
    return "Hello World"
