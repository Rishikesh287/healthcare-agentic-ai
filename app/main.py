from fastapi import FastAPI

# Load all SQLAlchemy models
from app import models

from app.api.router import api_router


app = FastAPI(
    title="AgentCare AI",
    version="1.0"
)

app.include_router(api_router)