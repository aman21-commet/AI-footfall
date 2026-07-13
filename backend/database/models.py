from sqlalchemy import Column, Integer, String, TIMESTAMP, text
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Camera(Base):
    __tablename__ = "cameras"

    id = Column(Integer, primary_key=True)
    camera_name = Column(String)
    location = Column(String)
    rtsp_url = Column(String, nullable=True)
    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )

class FootfallEvent(Base):
    __tablename__ = "footfall_events"

    id = Column(Integer, primary_key=True)
    camera_id = Column(Integer)
    person_track_id = Column(Integer)
    direction = Column(String)
    event_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )