import json
from ..models.user_modles import UserCreate
from ..services.user_auth import Register , login
from fastapi import APIRouter , HTTPException

router = APIRouter(prefix = "/auth" , tags = ["Authentication"])


@router.post("/register")
def register(user: UserCreate):
    result = Register(user)
    if result:
        return json.dumps({"messege"  : "ok"})
    return HTTPException(status_code = 400)

@router.post("/login")
def login_user(user: UserCreate):
    result = login(user)
    if result:
        return json.dumps({"messege"  : "ok"})
    return HTTPException(status_code = 400)
 