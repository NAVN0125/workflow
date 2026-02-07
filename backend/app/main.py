from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import engine, Base
from app.api.routes import sessions

Base.metadata.create_all(bind=engine)

app = FastAPI()

# 2. Add CORS (Allows your frontend at localhost:3000 to talk to this API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # In production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(sessions.router, prefix="/sessions")