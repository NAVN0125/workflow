from app.models.session import Session
from app.db.database import SessionLocal
from app.schemas.session import SessionCreate

def create_session(data: SessionCreate):
    db = SessionLocal()

    session = Session(
        session_name=data.session_name,
        duration=data.duration,
        tasks=data.tasks
    )

    db.add(session)
    db.commit()
    db.refresh(session)

    return session

def get_all_sessions():
    db = SessionLocal()
    return db.query(Session).all()

def delete_session(id: int):
    db = SessionLocal()
    db.query(Session).filter(Session.id == id).delete()
    db.commit()
    return {"message": "Session deleted successfully"}

def get_latest_session():
    db = SessionLocal()
    return db.query(Session).order_by(Session.id.desc()).first()