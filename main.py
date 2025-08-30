from datetime import datetime,timedelta
from typing import Optional
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
import uvicorn
from controller import router


app = FastAPI(title="HelloWorld with Security", version="1.0")
app.include_router(router,prefix="/api",tags=["api"])

if __name__ == "__main__":
    # 直接启动 Uvicorn 服务
    uvicorn.run(
        app="main:app",  # 指定 FastAPI 应用：格式为「文件名:应用实例名」
        host="0.0.0.0",  # 允许外部设备访问（如同一局域网的电脑/手机），仅本地访问可改为 "127.0.0.1"
        port=8000,       # 服务端口（默认 8000，可修改为其他未占用端口如 8080）
        reload=True      # 开发模式：代码修改后自动重启服务（生产环境需改为 False）
    )