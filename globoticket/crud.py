# from select import select

from sqlalchemy.orm import Session
from sqlalchemy import select

from globoticket.models import DBEvent

def get_dbevent(id: int, db: Session) -> DBEvent:
    """Retrieve a single event by id. Returns None if event is not found."""
    event = db.get(DBEvent, id)
    return event

def get_all_dbevents(db: Session) -> list[DBEvent]:
    """Retrieve all events from the database."""
    return db.execute(select(DBEvent)).scalars().all()