from fastapi import APIRouter
from sqlalchemy.orm import Session

from database.db import SessionLocal
from database.models import Camera
from schemas.camera import CameraCreate

router = APIRouter(
    prefix="/cameras",
    tags=["Cameras"]
)


@router.post("/")
def create_camera(payload: CameraCreate):

    db: Session = SessionLocal()

    camera = Camera(
        camera_name=payload.camera_name,
        location=payload.location,
        rtsp_url=payload.rtsp_url
    )

    db.add(camera)
    db.commit()
    db.refresh(camera)

    return camera


@router.get("/")
def get_cameras():

    db: Session = SessionLocal()

    return db.query(Camera).all()