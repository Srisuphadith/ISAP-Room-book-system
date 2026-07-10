
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from .user_service import UserService
from ..repositories.room_repository import RoomRepository
from ..models.room import Room
from typing import List
from fastapi import HTTPException
from ..dto.room_dto import RoomRequest


class RoomService():
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def getRoomList(self) -> List[Room]:
        repo = RoomRepository(self.db_session)
        return repo.getRoomList()

    def createRoom(self, user_id: int, req_data: RoomRequest):
        repo_user = UserService(self.db_session)
        is_admin = repo_user.isAdmin(user_id)
        if is_admin is None:
            raise HTTPException(status_code=404, detail="you are not admin.")
        try:
            room_repo = RoomRepository(self.db_session)
            room_repo.createRoom(req_data.toModel())
        except SQLAlchemyError:
            raise HTTPException(status_code=404, detail="can't create room")
