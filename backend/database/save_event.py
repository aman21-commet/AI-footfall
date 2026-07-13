from database.db import SessionLocal
from database.models import FootfallEvent


def save_footfall_event(track_id):

    db = SessionLocal()

    try:

        event = FootfallEvent(
            camera_id=1,
            person_track_id=track_id,
            direction="FOOTFALL"
        )

        db.add(event)
        db.commit()

        print(f"Saved Event -> {track_id}")

    except Exception as e:
        print("DB Error:", e)

    finally:
        db.close()