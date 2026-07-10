from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..dto.common_dto import BodyResponseData, IdResponse,BodyResponse
from ..dto.room_dto import RoomRequest
from ..services.jwt import getCurrentUser
from ..services.room_service import RoomService
from ..dto.room_dto import RoomResponse
from typing import List
router = APIRouter(prefix="/room", tags=['room'])

@router.get('/',response_model=BodyResponseData[List[RoomResponse]])
def get_room_list(user_data= Depends(getCurrentUser),db:Session = Depends(get_db)):
    service = RoomService(db)
    return BodyResponseData(data=service.getRoomList())

@router.post('/',response_model=BodyResponse)
def create_room(req_data:RoomRequest,user_data= Depends(getCurrentUser),db:Session = Depends(get_db)):
    service = RoomService(db)
    service.createRoom(user_data["id"],req_data)
    return BodyResponse(
        message="room created sucessfully"
    )