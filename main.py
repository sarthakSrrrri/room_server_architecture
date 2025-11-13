from fastapi import FastAPI
from src.controller import user_controller
# from controller.user_controller import router

# Create FastAPI app instance
app = FastAPI(
    title="Chat Room Server - Basic Version",
    description="Simple backend with authentication (signup/login)",
    version="1.0.0"
)

# Include authentication routes
app.include_router(user_controller.router)

# Root endpoint for quick check
@app.get("/")
def root():
    return {"message": "Chat Room Server is running"}