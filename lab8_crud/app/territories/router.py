from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List

from app.common.db import get_db
from . import crud, schemas

router = APIRouter(prefix="/territories", tags=["territories"])

# --- Территории ---
@router.post("/", response_model=schemas.TerritoryRead, status_code=201)
def create_territory(territory: schemas.TerritoryCreate, db: Session = Depends(get_db)):
    return crud.create_territory(db, territory)

@router.get("/", response_model=List[schemas.TerritoryRead])
def list_territories(limit: int = 100, offset: int = 0, db: Session = Depends(get_db)):
    return crud.list_territories(db, limit, offset)

@router.get("/intersects", response_model=List[schemas.TerritoryRead])
def intersecting_territories(wkt: str = Query(..., description="WKT-полигон"), limit: int = 100, offset: int = 0, db: Session = Depends(get_db)):
    return crud.list_intersecting_territories(db, wkt, limit, offset)

@router.get("/{territory_id}", response_model=schemas.TerritoryRead)
def get_territory(territory_id: int, db: Session = Depends(get_db)):
    territory = crud.get_territory(db, territory_id)
    if not territory:
        raise HTTPException(status_code=404, detail="Territory not found")
    return territory

@router.put("/{territory_id}", response_model=schemas.TerritoryRead)
def update_territory(territory_id: int, update_data: schemas.TerritoryUpdate, db: Session = Depends(get_db)):
    updated = crud.update_territory(db, territory_id, update_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Territory not found")
    return updated

@router.delete("/{territory_id}", status_code=204)
def delete_territory(territory_id: int, db: Session = Depends(get_db)):
    if not crud.delete_territory(db, territory_id):
        raise HTTPException(status_code=404, detail="Territory not found")
    return

# --- Показатели ---
@router.post("/{territory_id}/metrics", response_model=schemas.TerritoryMetricRead, status_code=201)
def create_metric(territory_id: int, metric: schemas.TerritoryMetricCreate, db: Session = Depends(get_db)):
    if not crud.get_territory(db, territory_id):
        raise HTTPException(status_code=404, detail="Territory not found")
    return crud.create_metric(db, territory_id, metric)

@router.get("/{territory_id}/metrics", response_model=List[schemas.TerritoryMetricRead])
def list_metrics(territory_id: int, db: Session = Depends(get_db)):
    return crud.list_metrics_by_territory(db, territory_id)

@router.put("/{territory_id}/metrics/{metric_id}", response_model=schemas.TerritoryMetricRead)
def update_metric(territory_id: int, metric_id: int, update_data: schemas.TerritoryMetricUpdate, db: Session = Depends(get_db)):
    # проверка принадлежности показателя территории
    metrics = crud.list_metrics_by_territory(db, territory_id)
    if not any(m.id == metric_id for m in metrics):
        raise HTTPException(status_code=404, detail="Metric not found for this territory")
    updated = crud.update_metric(db, metric_id, update_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Metric not found")
    return updated

@router.delete("/{territory_id}/metrics/{metric_id}", status_code=204)
def delete_metric(territory_id: int, metric_id: int, db: Session = Depends(get_db)):
    metrics = crud.list_metrics_by_territory(db, territory_id)
    if not any(m.id == metric_id for m in metrics):
        raise HTTPException(status_code=404, detail="Metric not found for this territory")
    if not crud.delete_metric(db, metric_id):
        raise HTTPException(status_code=404, detail="Metric not found")
    return