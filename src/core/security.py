from datetime import datetime , timedelta, timezone
import json
from fastapi import logger
from jose import JWTError , jwt
# from passlib.context import CryptContext 
import logging
logger = logging.getLogger(__name__)
import bcrypt
import os 
from dotenv import load_dotenv

load_dotenv()
# JWT config

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE = os.getenv("ACCESS_TOKEN_EXPIRE")
user_db = {}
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
    password_match = bcrypt.checkpw(plain_password , hash_password)
    if password_match is True:
        print("\n\npassword matched...")
        return True
    return False
    # pass
    # return pwd_context.verify(plain_password , hash_password)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:

    to_encode = data.copy()
    logger.info("copying the data to encode...")
    if expires_delta is None: # if expire time does not recieve
        expires_delta = timedelta(minutes=ACCESS_TOKEN_EXPIRE)
    elif isinstance(expires_delta, int):  # if expire delta is not int 
        expires_delta = timedelta(minutes=expires_delta)
    print(f"type of datetime.now(timezone.utc) :   {type(datetime.now(timezone.utc))}")
    print(f"type of + expires_delta : {type(expires_delta)}")
    expire = str(datetime.now(timezone.utc)) + expires_delta

    # decoding expiry time
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, ALGORITHM) # encoding the token
    print("token created : " , encoded_jwt)
    logger.info("Authentication token has been generated successfully... ")
    # logger.info("this is encoded_token : ", encoded_jwt)
    return encoded_jwt

def decode_access_token(auth_token: str):

    try:
        decoded_payload = jwt.decode(auth_token , SECRET_KEY , ALGORITHM)
        print("Decoded JWT payload:")
        print(decoded_payload)
        return True
    except JWTError as e:
        print(f"Error decoding JWT: {e}")
        jwt.decode
    # pass

def check_user_in_db(username: str) -> bool:
    if username in user_db:
        logger.info("user already exist, please login.")
        return True
    return False


