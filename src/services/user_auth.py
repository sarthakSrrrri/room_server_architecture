from datetime import datetime , timedelta
import json
from ..core.security import password_hashing , password_verify , create_access_token , check_user_in_db , user_db , ACCESS_TOKEN_EXPIRE
from ..models.user_modles import UserCreate , Token


# class UserData:
    
def Register(user_name: str , password: str):
    user_existence = check_user_in_db(user_name)
    if user_existence is False:
        return json.dumps({"messege" : "user already exist"})
    user_db.update[user_name] = password_hashing(password) # adding new user in db
    return json.dumps({"messege" : "user register successfully"})

def login(user:UserCreate):
    stored_hash = user_db.get(user.username)
    password_verification = password_verify(user.password , stored_hash)
    auth_token = create_access_token(
            data = {"sub" : user.username},
            expires_delta = ACCESS_TOKEN_EXPIRE
        )
    return Token(access_token =auth_token )