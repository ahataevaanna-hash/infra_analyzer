from fastapi import FastAPI
from lab5_fastapi.config import AppConfig
from lab5_fastapi.routes.config_routes import router

app_config = AppConfig()

app = FastAPI(
    title=app_config.app_name,
    version=app_config.app_version,
    description=app_config.app_description,
)

app.include_router(router)

@app.get("/config/app")
async def get_app_config():
    return app_config.get_config()

@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI config demo"}