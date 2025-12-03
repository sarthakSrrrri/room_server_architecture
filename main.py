from fastapi import FastAPI , Depends
import uvicorn
from src.controller import user_controller
import logging
from src.core.security import user_db
from src.config.app_logger import app_logger
app_logger()

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Chat Room Server - Basic Version",
    description="Backend with authentication (signup/login)",
    version="1.0.0"

)

app.include_router(user_controller.router)

@app.get("/auth/user")
def root():
    # print(""user_db)
    logger.debug("Controller method reached")
    return {"user_data": user_db}

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
