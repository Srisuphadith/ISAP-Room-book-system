
from sqlalchemy.orm import Session,joinedload
from sqlalchemy.exc import SQLAlchemyError
# ---------------------- import all model ----------------------
from ..models.user import User
from ..models.role import Role
from ..models.reservation import Reservation
from ..models.room import Room
from ..models.room_type import RoomType
from ..models.admin_registration_tokem import AdminRegistrationToken
from ..dto.common_dto import IdResponse
# ---------------------- import all model ----------------------


class UserRepository:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def registerUser(self, new_user: User) -> IdResponse:
        try:
            self.db_session.add(new_user)
            self.db_session.commit()
            self.db_session.refresh(new_user)
            return IdResponse(id=new_user.id)
        except SQLAlchemyError:
            self.db_session.rollback()
            raise

    def getRoleId(self, role_name: str) -> Role | None:
        return self.db_session.query(Role).filter(Role.name == role_name).one_or_none()

    def isEnrollAdmin(self, staff_id: str) -> AdminRegistrationToken | None:
        return (self.db_session.query(AdminRegistrationToken)
                    .filter(AdminRegistrationToken.staff_id == staff_id,
                            AdminRegistrationToken.is_used == False,
                            AdminRegistrationToken.deleted_at.is_(None))
                .one_or_none())

    def isAdmin(self, user_id: int) -> User | None:
        return (self.db_session.query(User)
                .join(User.role)
                .filter(User.id == user_id, Role.name == "ADMIN",User.deleted_at.is_(None))
                .one_or_none())
