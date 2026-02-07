from fastapi import APIRouter
from app.schemas.session import SessionCreate, SessionOut
from app.services.session_service import create_session, get_all_sessions, delete_session, get_latest_session

router = APIRouter()

@router.post("/create-session", response_model=SessionOut)
def create(data: SessionCreate):
    return create_session(data)

@router.get("/get-session", response_model=list[SessionOut])
def get_all():
    return get_all_sessions()

@router.delete("/delete-session/{id}")
def delete(id: int):
    return delete_session(id)

@router.get("/get-latest-session", response_model=SessionOut)
def get_latest():
    return get_latest_session()