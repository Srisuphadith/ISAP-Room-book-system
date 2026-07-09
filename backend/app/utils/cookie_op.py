from fastapi import Response
from ..config import settings

def set_token(response:Response,
              access_token:str):
    # set cookie with jwt token
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=60 * settings.access_token_expire_minutes
    )
def unset_token(response:Response):
    response.delete_cookie(
        key="access_token",
        httponly=True,
        samesite="lax",
        secure=False  # production → True
    )