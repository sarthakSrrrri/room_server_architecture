from datetime import datetime , timedelta
from jose import JWTError , jwt
from passlib.context import CryptContext # for password hasing and matching

pwd_context = CryptContext(schema=["bcrypt"] , deprecated = "auto") # bcrypt is algo which we are using for pw hashing


# JWT config

SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE = 30

def password_hashing(password:str):  # password hashing
    pwd_context.hash(password)

def password_verify(plain_password:str ,  hash_password:str) -> bool:  # comparing plain and hash password
    return pwd_context.verify(plain_password , hash_password)


# creating access token for user

def access_token(data: dict , expires_delta: timedelta | None = None): # expires_delta after how much time token expire 

    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes = ACCESS_TOKEN_EXPIRE ))
    to_encode.update({"exp":expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, ALGORITHM)
    return encoded_jwt
    # pass
