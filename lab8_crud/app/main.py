from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from app.territories.router import router as territories_router

app = FastAPI(
    title="Urban Spatial Database API",
    description="CRUD-сервис для городских территорий и показателей (PostGIS)",
    version="1.0.0",
)

app.include_router(territories_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/")
def root():
    return RedirectResponse(url="/docs")