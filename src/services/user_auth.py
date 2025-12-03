# user_auth.py

from datetime import datetime , timedelta
import json
import os
from ..core.security import password_hashing , password_verify , create_access_token , check_user_in_db , user_db ,decode_access_token , ACCESS_TOKEN_EXPIRE
from ..models.user_modles import UserCreate , Token
from fastapi import HTTPException
import logging
logger = logging.getLogger(__name__)
# class UserData:
    
def Register(username: str , password: str):
    print("\n\nchecking user exist or not...")
    logger.info("checking user exist or not...")
    user_existence = check_user_in_db(username)
    if user_existence is False: # if user not exist , create new user

    # if user_existence is True:
    #     return json.dumps({"messege" : "user does not exist"})
        logger.info("Creating new user")
        user_db[username] = password_hashing(password)

        # user_db.update({"username" : username , "password" : password })
        print("updating DB...\n" , user_db)
        return True
    #     return json.dumps({"messege" : "user register successfully"})
    return False

def login(user:UserCreate):
    user_exist = check_user_in_db(user.username)
    if user_exist is False:
           raise HTTPException(status_code = 400 , detail = "user does not exist , register yourself first.")
    print("user is registerd...")
    stored_hash = user_db.get(user.username)
    password_verification = password_verify(str(user.password).encode('utf-8') , stored_hash) # calling the verification 
    if password_verification is False:
        raise HTTPException(status_code = 400 , detail = "password is incorrect")
    auth_token = create_access_token(
                    data = {"sub" : user.username},
                    expires_delta = ACCESS_TOKEN_EXPIRE
                )
    print(f"this is auth_token : {auth_token}" )
    user_db[user.username] =  auth_token
    return auth_token