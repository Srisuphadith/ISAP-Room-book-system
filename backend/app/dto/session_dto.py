from pydantic import BaseModel, field_validator,Field
from typing import Generic, Optional, TypeVar

class LoginRequest(BaseModel):
    username:str = Field(min_length=1)
    password:str = Field(min_length=1)
