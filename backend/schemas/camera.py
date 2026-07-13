from pydantic import BaseModel


class CameraCreate(BaseModel):
    camera_name: str
    location: str
    rtsp_url: str | None = None