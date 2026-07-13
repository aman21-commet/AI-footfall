from fastapi import APIRouter
from sqlalchemy import func, desc

from database.db import SessionLocal
from database.models import FootfallEvent

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/")
def get_analytics():

    db = SessionLocal()

    entries = (
        db.query(FootfallEvent)
        .filter(FootfallEvent.direction == "FOOTFALL")
        .count()
    )

    exits = (
        db.query(FootfallEvent)
        .filter(FootfallEvent.direction == "EXIT")
        .count()
    )

    recent_events = (
        db.query(FootfallEvent)
        .order_by(desc(FootfallEvent.event_time))
        .limit(20)
        .all()
    )

    return {
        "entries": entries,
        "exits": exits,
        "current_count": entries - exits,
        "recent_events": [
            {
                "id": e.id,
                "direction": e.direction,
                "person_track_id": e.person_track_id,
                "event_time": str(e.event_time)
            }
            for e in recent_events
        ]
    }