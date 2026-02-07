from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Mental Health Analyzer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add local FFmpeg to PATH
import os
ffmpeg_path = os.path.join(os.getcwd(), "backend", "ffmpeg", "bin")
if os.path.exists(ffmpeg_path):
    os.environ["PATH"] += os.pathsep + ffmpeg_path
    print(f"Added FFmpeg to PATH: {ffmpeg_path}")

@app.get("/")
def read_root():
    return {"message": "Mental Health Analyzer API is running", "firebase_status": "configured"}

from backend.app.api.endpoints import router as api_router
app.include_router(api_router, prefix="/api")
