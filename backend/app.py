from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.cameras import router as camera_router
from routes.footfall import router as footfall_router
from routes.analytics import router as analytics_router


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(camera_router)
app.include_router(footfall_router)
app.include_router(analytics_router)


@app.get("/")
def home():
    return {
        "message": "Footfall AI API Running"
    }