from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session
from ..database import get_db
from ..dto.session_dto import LoginRequest
from ..services.jwt import getCurrentUser
from ..services.session_service import SessionService
from ..utils.cookie_op import set_token, unset_token
from ..dto.common_dto import BodyResponse, BodyResponseData, IdResponse
router = APIRouter(prefix="/session", tags=['session'])


@router.get('/', response_model=BodyResponseData[IdResponse])
def fetch_me(user_data=Depends(getCurrentUser)):
    return BodyResponseData(message="fetch me success",
                            data=user_data)


@router.post('/', response_model=BodyResponse)
def login(req_data: LoginRequest, response: Response, db: Session = Depends(get_db)):
    service = SessionService(db)
    access_token = service.loginProcess(req_data)
    set_token(response, access_token)
    return BodyResponse(message="login success")


@router.delete('/', response_model=BodyResponse)
def logout(response: Response):
    unset_token(response)
    return BodyResponse(message="logout success")
