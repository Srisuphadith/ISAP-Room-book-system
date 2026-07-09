from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..dto.user_dto import AdminRegisterRequest
from ..services.user_service import UserService
from ..dto.common_dto import BodyResponseData, IdResponse
router = APIRouter(prefix="/admin", tags=['admin'])


@router.post("/", response_model=BodyResponseData[IdResponse])
def admin_register(req_data: AdminRegisterRequest, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.adminRegister(req_data)
    return BodyResponseData(message="Admin registered successfully", data=IdResponse(id=user.id))
