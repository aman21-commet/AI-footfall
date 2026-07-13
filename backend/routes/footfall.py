from fastapi import APIRouter
from sqlalchemy.orm import Session

from database.db import SessionLocal
from database.models import FootfallEvent
from schemas.footfall import FootfallEventCreate

router = APIRouter(
    prefix="/footfall-events",
    tags=["Footfall Events"]
)


@router.post("/")
def create_event(payload: FootfallEventCreate):

    db: Session = SessionLocal()

    event = FootfallEvent(
        camera_id=payload.camera_id,
        person_track_id=payload.person_track_id,
        direction=payload.direction
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event


@router.get("/")
def get_events():

    db: Session = SessionLocal()

    return db.query(FootfallEvent).all()