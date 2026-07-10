
from sqlalchemy.orm import Session
from .user_service import UserService
from ..repositories.room_repository import RoomRepository
from ..models.room import Room
from typing import List
class RoomService():
    def __init__(self,db_session:Session):
        self.db_session = db_session
    def getRoomList(self) -> List[Room]:
        repo = RoomRepository(self.db_session)
        return repo.getRoomList()