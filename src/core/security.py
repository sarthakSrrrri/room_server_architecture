from datetime import datetime , timedelta, timezone
import json
from jose import JWTError , jwt
from passlib.context import CryptContext # for password hasing and matching

# user database

user_db = {
    # "sarthak@mail.com" : {"password":"sarthak", "username" : "sarthak1480"},
    # "test@example.com" : {"id" : 2,  "user_name" : "test@example.com", "password":"test", "username" : "test1480"}
} 

# password table to store hash  

# password_table = {
#     {"username" : "sarthak1480" , "hash_password" : ""},
#     {"username" : "test1480" , "hash_password" : ""}
# }



# JWT config

SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE = 30 # will expire after 30

pwd_context = CryptContext(schemes=["bcrypt"] , deprecated = "auto") # bcrypt is algo which we are using for pw hashing


def password_hashing(password:str) -> str:  # password hashing
    """
    Parameters requires plain password to convert into hashing
    - password : password
    """
    if password is not str:
        pass
    pwd_context.hash(password)

def password_verify(plain_password:str ,  hash_password:str) -> bool:  # comparing plain and hash password
    """
    Parameters requires plain password and hash password to verify the password
    - plain_password : password str
    - hash_password : hash password 
    """
    return pwd_context.verify(plain_password , hash_password)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    if expires_delta is None:
        expires_delta = timedelta(minutes=ACCESS_TOKEN_EXPIRE)
    elif isinstance(expires_delta, int):
        expires_delta = timedelta(minutes=expires_delta)
    expire = datetime.now(timezone.utc) + expires_delta
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


    


def check_user_in_db(user_name: str) -> bool:
    if user_name not in user_db:
        return False
    return True

    #     # return json.dump({"messege" : "password is incorrect"})
    # if user_name not in user_db:
    #     pass
    # return True


