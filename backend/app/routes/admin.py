from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..dto.user_dto import AdminRegisterRequest
from ..services.user_service import UserService
router = APIRouter(prefix="/admin", tags=['admin'])


@router.post("/")
def admin_register(req_data: AdminRegisterRequest, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.adminRegister(req_data)
