from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..dto.user_dto import UserRegisterRequest
from ..services.user_service import UserService
router = APIRouter(prefix="/user", tags=['user'])


@router.post("/")
def user_register(req_data: UserRegisterRequest, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.userRegister(req_data)
