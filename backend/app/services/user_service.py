from ..repositories.user_repository import UserRepository
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException
from ..utils.password import hashPassword
from ..dto.user_dto import UserRegisterRequest, AdminRegisterRequest
from ..dto.common_dto import IdResponse
from ..models.user import User


class UserService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def userRegister(self, req_data: UserRegisterRequest) -> IdResponse:
        repo = UserRepository(self.db_session)
        role_id = repo.getRoleId('USER')
        if role_id is None:
            raise HTTPException(status_code=401, detail="role not found")
        try:
            new_user = req_data.toModel()
            new_user.role_id = role_id.id
            new_user = repo.registerUser(new_user)
            return new_user
        except SQLAlchemyError as e:
            print(e)
            raise HTTPException(status_code=401, detail="can't register")

    def adminRegister(self, req_data: AdminRegisterRequest) -> IdResponse:
        repo = UserRepository(self.db_session)
        role_id = repo.getRoleId('ADMIN')
        if role_id is None:
            raise HTTPException(status_code=401, detail="role not found")
        isEnroll = repo.isEnrollAdmin(req_data.staff_id)
        if isEnroll is None:
            raise HTTPException(status_code=401, detail="you are not admin")
        try:
            new_user = req_data.toModel()
            new_user.role_id = role_id.id
            new_user.staff_id = req_data.staff_id
            new_user = repo.registerUser(new_user)
            return new_user
        except SQLAlchemyError as e:
            print(e)
            raise HTTPException(status_code=401, detail="can't register")

    def isAdmin(self, user_id: int) -> User | None:
        repo = UserRepository(self.db_session)
        return repo.isAdmin(user_id)
