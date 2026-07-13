from pydantic import BaseModel


class FootfallEventCreate(BaseModel):
    camera_id: int
    person_track_id: int
    direction: str