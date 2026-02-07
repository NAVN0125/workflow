from pydantic import BaseModel
from typing import List, Union

class SessionCreate(BaseModel):
    session_name: str
    duration: int
    tasks: List[List[Union[str, bool]]]

class SessionOut(BaseModel):
    id: int
    session_name: str
    duration: int
    tasks: List[List[Union[str, bool]]]

    class Config:
        from_attributes = True # Allows Pydantic to read SQLAlchemy models