from fastapi import FastAPI
from app.api import api_router
from app.core.config import settings

from app.api.icd_routes import router as icd_router

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(api_router, prefix="/api")
app.include_router(icd_router, prefix="/api/icd", tags=["ICD-10 Search"])

@app.get("/")
def read_root():
    return {"message": f"Welcome to {settings.PROJECT_NAME}"}
