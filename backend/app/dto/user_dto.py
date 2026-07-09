from pydantic import BaseModel, field_validator
import re
from typing import Generic, Optional, TypeVar
from ..models.user import User
from ..utils.password import hashPassword


class UserRegisterRequest(BaseModel):
    username: str
    password: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if len(value) < 10:
            raise ValueError("Password must be at least 8 characters")

        if not re.search(r"[A-Z]", value):
            raise ValueError(
                "Password must contain at least one uppercase letter")

        if not re.search(r"[a-z]", value):
            raise ValueError(
                "Password must contain at least one lowercase letter")

        if not re.search(r"\d", value):
            raise ValueError("Password must contain at least one number")

        return value

    def toModel(self) -> User:

        return User(
            username=self.username,
            password_hash=hashPassword(self.password)
        )


class AdminRegisterRequest(BaseModel):
    username: str
    password: str
    staff_id: str


    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if len(value) < 10:
            raise ValueError("Password must be at least 8 characters")

        if not re.search(r"[A-Z]", value):
            raise ValueError(
                "Password must contain at least one uppercase letter")

        if not re.search(r"[a-z]", value):
            raise ValueError(
                "Password must contain at least one lowercase letter")

        if not re.search(r"\d", value):
            raise ValueError("Password must contain at least one number")

        return value
    
    def toModel(self) -> User:

        return User(
            username=self.username,
            password_hash=hashPassword(self.password),
            staff_id=self.staff_id
        )

