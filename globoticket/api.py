"""
api.py
---

The REST Api for the Globoticket events database.
"""
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from starlette.staticfiles import StaticFiles

from globoticket.database import SessionLocal
from globoticket.models import DBEvent
from globoticket.schemas import Event
from globoticket.crud import get_dbevent, get_all_dbevents

app = FastAPI()

PROJECT_ROOT = Path(__file__).parent.parent


def get_session() -> Session:
    session = SessionLocal()
    try:
        yield session # Kind of like a return, but for generators. Allows the function to be resumed later. A very powerful feature that pauses the execution and saves it's local state. When this generator function is called again, the function resumes execution right after the yield statement.
    finally:
        session.close()

#Annotated is a special python type not usually used outside of FastAPI. It allows us to add metadata to the type hint. In this case, we are telling the FastAPI annotated function that the db parameter should be provided by the get_session dependency and it expects the response to be of type 'Session'.
@app.get("/event/{id}", response_model=Event)
def get_event(id: int, db: Annotated[Session, Depends(get_session)]) -> DBEvent:
    """Retrieve a single event by id. Returns status 404 if event is not found."""
    event = get_dbevent(id, db)
    if event is None:
        raise HTTPException(status_code=404, detail=f"No product with id {id}")
    return event


@app.get("/event/", response_model=list[Event])
def get_all_events(db: Annotated[Session, Depends(get_session)]) -> list[DBEvent]:
    return get_all_dbevents(db)


# This should come AFTER all other endpoints
app.mount("/", StaticFiles(directory=PROJECT_ROOT / "static", html=True))
