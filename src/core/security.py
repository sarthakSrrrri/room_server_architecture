from datetime import datetime , timedelta, timezone
import json
from fastapi import logger
from jose import JWTError , jwt
# from passlib.context import CryptContext 
import logging
logger = logging.getLogger(__name__)
import bcrypt


# user database

user_db = {}

# password table to store hash  

# password_table = {
#     {"username" : "sarthak1480" , "hash_password" : ""},
#     {"username" : "test1480" , "hash_password" : ""}
# }


# JWT config

SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE = 30 # will expire after 30

# pwd_context = CryptContext(schemes=["bcrypt"] , deprecated = "auto") 
salt = bcrypt.gensalt()


def password_hashing(password: str) -> str: 
    """
    Parameters requires plain password to convert into hashing
    - password : password

    """
    encoded_password = str(password).encode('utf-8')
    hash_password = bcrypt.hashpw(encoded_password , salt)
    # logging.info("returning hash password : " , hash_password)
    print("\n\nreturning hash password : " , hash_password)
    return hash_password


def password_verify(plain_password:str ,  hash_password:str) -> bool:  # comparing plain and hash password

    """
    Parameters requires plain password and hash password to verify the password
    - plain_password : password str
    - hash_password : hash password 
    """
    logger.info("verifying password...")
    pass
    # return pwd_context.verify(plain_password , hash_password)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:

    to_encode = data.copy()
    logger.info("copying the data to encode...")
    if expires_delta is None:
        expires_delta = timedelta(minutes=ACCESS_TOKEN_EXPIRE)
    elif isinstance(expires_delta, int):  # if expire delta is not int 
        expires_delta = timedelta(minutes=expires_delta)
    expire = datetime.now(timezone.utc) + expires_delta
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM) # encoding the token
    print("token created : " , encoded_jwt)
    logger.info("Authentication token has been generated successfully... ")
    # logger.info("this is encoded_token : ", encoded_jwt)
    return encoded_jwt


def check_user_in_db(username: str) -> bool:
    if username in user_db:
        logger.info("user already exist, please login.")
        return True
    return False


