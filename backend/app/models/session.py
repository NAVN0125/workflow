from sqlalchemy import Column, Integer, String, JSON
from app.db.database import Base

class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True, index=True)
    session_name = Column(String)
    duration = Column(Integer)
    tasks = Column(JSON)