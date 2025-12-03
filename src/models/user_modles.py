from pydantic import BaseModel

# Model for user signup request
class UserCreate(BaseModel):
    username: str
    password: str



# Model for JWT token response after successful login
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

    # class Setting:
    #     file = ".env"

class LoginResponceBody(BaseModel):
    messege : str
    