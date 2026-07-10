
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
# ---------------------- import all model ----------------------
from ..models.user import User
from ..models.role import Role
from ..models.reservation import Reservation
from ..models.room import Room
from ..models.room_type import RoomType
from ..models.admin_registration_tokem import AdminRegistrationToken

# ---------------------- import all model ----------------------
from typing import List

class RoomRepository:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def getRoomList(self) ->List[Room]:
        return (self.db_session.query(Room)
                .filter(Room.deleted_at.is_(None))
                .all())
