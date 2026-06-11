from sqlalchemy.orm import Session
from geoalchemy2 import WKTElement
from sqlalchemy import func

from . import models, schemas

def _geom_from_wkt(wkt_str: str) -> WKTElement:
    return WKTElement(wkt_str, srid=4326)

def get_territory(db: Session, territory_id: int):
    return db.query(
        models.Territory.id,
        models.Territory.name,
        models.Territory.territory_type,
        models.Territory.level,
        models.Territory.description,
        func.ST_AsText(models.Territory.geom).label("geom_wkt"),
        models.Territory.created_at,
    ).filter(models.Territory.id == territory_id).first()

def list_territories(db: Session, limit: int = 100, offset: int = 0):
    return db.query(
        models.Territory.id,
        models.Territory.name,
        models.Territory.territory_type,
        models.Territory.level,
        models.Territory.description,
        func.ST_AsText(models.Territory.geom).label("geom_wkt"),
        models.Territory.created_at,
    ).order_by(models.Territory.id).limit(limit).offset(offset).all()

def create_territory(db: Session, data: schemas.TerritoryCreate):
    geom = _geom_from_wkt(data.geom_wkt)
    territory = models.Territory(
        name=data.name,
        territory_type=data.territory_type,
        level=data.level,
        description=data.description,
        geom=geom,
    )
    db.add(territory)
    db.commit()
    db.refresh(territory)
    return get_territory(db, territory.id)

def update_territory(db: Session, territory_id: int, data: schemas.TerritoryUpdate):
    territory = db.get(models.Territory, territory_id)
    if not territory:
        return None
    update_data = data.model_dump(exclude_unset=True)
    if "geom_wkt" in update_data:
        update_data["geom"] = _geom_from_wkt(update_data.pop("geom_wkt"))
    for key, value in update_data.items():
        setattr(territory, key, value)
    db.commit()
    db.refresh(territory)
    return get_territory(db, territory_id)

def delete_territory(db: Session, territory_id: int):
    territory = db.get(models.Territory, territory_id)
    if not territory:
        return False
    db.delete(territory)
    db.commit()
    return True

def list_intersecting_territories(db: Session, wkt: str, limit: int = 100, offset: int = 0):
    search_geom = _geom_from_wkt(wkt)
    return db.query(
        models.Territory.id,
        models.Territory.name,
        models.Territory.territory_type,
        models.Territory.level,
        models.Territory.description,
        func.ST_AsText(models.Territory.geom).label("geom_wkt"),
        models.Territory.created_at,
    ).filter(func.ST_Intersects(models.Territory.geom, search_geom)).order_by(models.Territory.id).limit(limit).offset(offset).all()

def create_metric(db: Session, territory_id: int, data: schemas.TerritoryMetricCreate):
    metric = models.TerritoryMetric(territory_id=territory_id, **data.model_dump())
    db.add(metric)
    db.commit()
    db.refresh(metric)
    return metric

def list_metrics_by_territory(db: Session, territory_id: int):
    return db.query(models.TerritoryMetric).filter(models.TerritoryMetric.territory_id == territory_id).order_by(models.TerritoryMetric.year).all()

def update_metric(db: Session, metric_id: int, data: schemas.TerritoryMetricUpdate):
    metric = db.get(models.TerritoryMetric, metric_id)
    if not metric:
        return None
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(metric, key, value)
    db.commit()
    db.refresh(metric)
    return metric

def delete_metric(db: Session, metric_id: int):
    metric = db.get(models.TerritoryMetric, metric_id)
    if not metric:
        return False
    db.delete(metric)
    db.commit()
    return True