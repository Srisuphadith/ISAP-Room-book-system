from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import user,admin,session,room
from .config import settings
app = FastAPI(
    title="ISAP CPE Book room system",
    description="Backend API for CPE book system",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.allow_origin_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(admin.router)
app.include_router(session.router)
app.include_router(room.router)