from passlib.context import CryptContext
from typing import Optional
from vo import User,UserInDB,Token,TokenData
from datetime import datetime,timedelta
from jose import JWTError, jwt
from fastapi.security import OAuth2PasswordBearer
from fastapi import HTTPException,Depends,status
SECRET_KEY = "your-secret-key-keep-it-safe-1234567890abcdef"  # 生产环境需更换
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30



users_db= {
    "test": {
        "username": "test",
        "password": "$2b$12$pFTHBQ.I3CZpK1MBcIlx6.Oz6kPzZqPKZ8n9AKCDjoc1BFrZ573ke",  # 123456加密后
    }
}

# 密码加密上下文
# 替换 bcrypt 为 sha256_crypt（无需额外依赖）
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """验证密码"""

    return pwd_context.verify(plain_password, hashed_password)

def get_user(db, username: str) -> Optional[UserInDB]:
    """获取用户信息"""
    print(db,username,"`1212`")
    if username in db:

        user_dict = db[username]
        print(user_dict)
        return UserInDB(**user_dict)
    return None

def authenticate_user(fake_db, username: str, password: str) -> Optional[UserInDB]:
    """验证用户身份"""
    user = get_user(fake_db, username)
    if not user:
        return None
    if not verify_password(password, user.password):
        return None
    return user

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """创建访问令牌"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# 工具函数
async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    """获取当前登录用户"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无法验证凭据",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    if username not in users_db:
        raise credentials_exception

    return User(username=username)