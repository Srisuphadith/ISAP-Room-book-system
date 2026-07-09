from sqlalchemy.orm import Session
from ..dto.session_dto import LoginRequest
from ..repositories.session_repository import SessionRepository
from fastapi import HTTPException
from ..utils.password import verifyPassword
from ..services.jwt import createAccessToken
from datetime import timedelta
from ..config import settings


class SessionService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def loginProcess(self, req_data: LoginRequest):
        repo = SessionRepository(self.db_session)
        user = repo.findUser(req_data.username)
        if user is None:
            raise HTTPException(status_code=401, detail="user not found")
        if verifyPassword(req_data.password, user.password_hash) is False:
            raise HTTPException(status_code=401, detail="password not match")
        return createAccessToken(data={"sub": str(user.id)}, expire_delta=timedelta(minutes=settings.access_token_expire_minutes))
