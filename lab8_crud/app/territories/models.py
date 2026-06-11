from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from app.common.db import Base

class Territory(Base):
    __tablename__ = "territories"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    territory_type = Column(String(100), nullable=False)
    level = Column(Integer, nullable=False)
    description = Column(String(500), nullable=True)
    geom = Column(Geometry("MULTIPOLYGON", srid=4326), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    metrics = relationship("TerritoryMetric", back_populates="territory", cascade="all, delete-orphan")

    __table_args__ = (
        CheckConstraint("level >= 0", name="ck_territories_level_non_negative"),
    )

class TerritoryMetric(Base):
    __tablename__ = "territory_metrics"

    id = Column(Integer, primary_key=True)
    territory_id = Column(Integer, ForeignKey("territories.id", ondelete="CASCADE"), nullable=False)
    year = Column(Integer, nullable=False)
    population = Column(Integer, nullable=True)
    area_km2 = Column(Numeric(12, 2), nullable=True)
    source = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    territory = relationship("Territory", back_populates="metrics")