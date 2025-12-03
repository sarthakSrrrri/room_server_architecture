from pydantic import BaseModel
from typing import List, Optional

# Model for creating a new chat room
class RoomCreate(BaseModel):
    room_name: str
    created_by: str  # username of the creator

# Model representing a chat message
class Message(BaseModel):
    sender: str
    content: str

# Model representing a chat room with messages
class Room(BaseModel):
    room_code: str
    room_name: str
    created_by: str
    members: List[str] = []
    messages: List[Message] = []

class RoomToken(BaseModel):
    pass
