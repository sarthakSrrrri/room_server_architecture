import json
from ..models.user_modles import LoginResponceBody, UserCreate
from ..services.user_auth import Register , login
from fastapi import APIRouter , HTTPException , status

router = APIRouter(prefix = "/auth" , tags = ["Authentication"])


@router.post("/register" , status_code = status.HTTP_200_OK)
def register(user: UserCreate):
    print("this is user" ,  user)
    result = Register(user.username , user.password)
    if result is True:

        return json.dumps({"messege"  : "New user created successfully."})
    return HTTPException(status_code = 400 , detail = "User already exist")

@router.post("/login" ,  response_model = LoginResponceBody)
def login_user(user: UserCreate):
    token = login(user)
    if token:
        return {"messege"  : "login successfull.",
                "token" : token}
    return HTTPException(status_code = 400)
    