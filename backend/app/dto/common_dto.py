from pydantic import BaseModel
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class BodyResponseStatus:
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"


class BodyResponse(BaseModel):
    """Base response wrapper สำหรับทุก endpoint"""
    status: str = BodyResponseStatus.SUCCESS
    message: Optional[str] = None
    error_message: Optional[str] = None
    error_code: Optional[str] = None


class BodyResponseData(BodyResponse, Generic[T]):
    """Response wrapper ที่มี data payload"""
    data: Optional[T] = None


class IdResponse(BaseModel):
    id: Optional[int] = None
