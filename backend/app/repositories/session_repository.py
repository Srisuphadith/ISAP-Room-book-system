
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


class SessionRepository:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def findUser(self, username: str) -> User | None:
        return (self.db_session.query(User)
                .filter(User.username == username,
                        User.deleted_at.is_(None))
                .one_or_none())
