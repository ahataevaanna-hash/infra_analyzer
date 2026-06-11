# src/infra_analyzer/core/geometry.py

import geopandas as gpd
from loguru import logger

from ..exceptions import InvalidRadiusError


def ensure_metric_crs(gdf: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    """
    Переводит GeoDataFrame в метрическую проекцию (EPSG:3857).
    Если исходный CRS не задан, выбрасывает ValueError.
    """
    if gdf.crs is None:
        raise ValueError("GeoDataFrame не имеет CRS. Задайте его.")
    if gdf.crs.is_geographic:
        gdf = gdf.to_crs(epsg=3857)
        logger.info("CRS преобразован в EPSG:3857 (метрический)")
    return gdf


def create_buffer(gdf: gpd.GeoDataFrame, radius: float) -> gpd.GeoDataFrame:
    """
    Создаёт буфер заданного радиуса (в метрах) вокруг геометрий.
    """
    if radius <= 0:
        raise InvalidRadiusError(f"Радиус должен быть положительным, передан {radius}")
    gdf_metric = ensure_metric_crs(gdf)
    buffered = gdf_metric.copy()
    buffered.geometry = buffered.geometry.buffer(radius)
    logger.info(f"Создан буфер радиусом {radius} м для {len(buffered)} объектов")
    return buffered
