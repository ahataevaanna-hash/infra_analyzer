from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from lab5_fastapi.services.runtime_config_service import RuntimeConfigService

router = APIRouter()
runtime_service = RuntimeConfigService()

class RuntimeConfigUpdate(BaseModel):
    log_level: Optional[str] = None
    feature_flag: Optional[bool] = None
    maintenance_mode: Optional[bool] = None
    runtime_message: Optional[str] = None

@router.get("/health")
async def health():
    return {"status": "ok"}

@router.get("/config/runtime")
async def get_runtime_config():
    return runtime_service.get_all()

@router.put("/config/runtime")
async def update_runtime_config(update: RuntimeConfigUpdate):
    new_values = {k: v for k, v in update.dict().items() if v is not None}
    if not new_values:
        raise HTTPException(status_code=400, detail="No valid fields to update")
    updated = runtime_service.update(new_values)
    return updated