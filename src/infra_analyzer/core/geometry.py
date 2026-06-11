import geopandas as gpd
from loguru import logger

from ..exceptions import InvalidRadiusError


def ensure_metric_crs(gdf: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    """
    Converts a GeoDataFrame to a metric projection (EPSG:3857).
    Raises ValueError if the original CRS is not set.
    """
    if gdf.crs is None:
        raise ValueError("GeoDataFrame has no CRS. Please set it.")
    if gdf.crs.is_geographic:
        gdf = gdf.to_crs(epsg=3857)
        logger.info("CRS converted to EPSG:3857 (metric)")
    return gdf


def create_buffer(gdf: gpd.GeoDataFrame, radius: float) -> gpd.GeoDataFrame:
    """
    Creates a buffer of the given radius (in meters) around the geometries.
    """
    if radius <= 0:
        raise InvalidRadiusError(f"Radius must be positive, got {radius}")
    gdf_metric = ensure_metric_crs(gdf)
    buffered = gdf_metric.copy()
    buffered.geometry = buffered.geometry.buffer(radius)
    logger.info(f"Created buffer with radius {radius} m for {len(buffered)} objects")
    return buffered
