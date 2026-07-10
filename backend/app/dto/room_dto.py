
from pydantic import BaseModel
from ..models.room import Room


class RoomRequest(BaseModel):
    name: str
    room_type_id: int
    location: str
    is_active: bool

    def toModel(self) -> Room:
        return Room(
            name=self.name,
            room_type_id=self.room_type_id,
            location=self.location,
            is_active=self.is_active
        )
    
class RoomResponse(BaseModel):
    name: str
    room_type_id: int
    location: str
    is_active: bool
