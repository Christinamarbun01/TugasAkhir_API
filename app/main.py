from fastapi import FastAPI
from app.routers import detections

app = FastAPI(
    title="API Deteksi Kematangan Buah",
    description="Backend untuk deteksi kematangan buah",
    version="1.0.0"
)

app.include_router(detections.router)

@app.get("/")
def home():
    return {"message": "API Deteksi Kematangan Buah aktif!"}
