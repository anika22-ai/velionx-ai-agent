from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models import VelionxRequest
from app.api import velionx_pipeline

# Create app ONCE
app = FastAPI(title="Velionx AI Agent")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # allow all websites
    allow_credentials=True,
    allow_methods=["*"],       # allow GET, POST, etc
    allow_headers=["*"],
)

# API endpoint
@app.post("/velionx/analyse")
def analyse(data: VelionxRequest):
    return velionx_pipeline(data)
