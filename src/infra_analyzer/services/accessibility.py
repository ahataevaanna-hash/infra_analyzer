# src/infra_analyzer/services/accessibility.py

import geopandas as gpd
from loguru import logger

from ..core.geometry import create_buffer, ensure_metric_crs
from ..exceptions import CRSMismatchError, EmptyDataError


def count_within_radius(
    houses_gdf: gpd.GeoDataFrame, objects_gdf: gpd.GeoDataFrame, radius: float
) -> gpd.GeoDataFrame:
    """
    Для каждого дома возвращает количество объектов инфраструктуры в радиусе `radius` (метры).
    Возвращает копию houses_gdf с добавленной колонкой 'count_within_radius'.
    """
    if houses_gdf.empty or objects_gdf.empty:
        raise EmptyDataError("Один из входных GeoDataFrame пуст")
    if houses_gdf.crs != objects_gdf.crs:
        raise CRSMismatchError(
            f"CRS домов {houses_gdf.crs} != CRS объектов {objects_gdf.crs}"
        )

    houses_metric = ensure_metric_crs(houses_gdf)
    objects_metric = ensure_metric_crs(objects_gdf)

    houses_buffered = create_buffer(houses_metric, radius)

    joined = gpd.sjoin(
        houses_buffered, objects_metric, how="left", predicate="contains"
    )
    counts = joined.groupby(joined.index).size()

    result = houses_gdf.copy()
    result["count_within_radius"] = counts
    result["count_within_radius"] = result["count_within_radius"].fillna(0).astype(int)
    logger.info(
        f"Подсчитано количество объектов в радиусе {radius} м для {len(result)} домов"
    )
    return result


def unserved_objects(
    houses_gdf: gpd.GeoDataFrame, objects_gdf: gpd.GeoDataFrame, radius: float
) -> gpd.GeoDataFrame:
    """Возвращает дома, у которых нет ни одного объекта в радиусе radius."""
    with_counts = count_within_radius(houses_gdf, objects_gdf, radius)
    unserved = with_counts[with_counts["count_within_radius"] == 0].copy()
    logger.info(f"Найдено {len(unserved)} необслуженных домов")
    return unserved


def accessibility_ratio(
    houses_gdf: gpd.GeoDataFrame, objects_gdf: gpd.GeoDataFrame, radius: float
) -> float:
    """Доля домов, имеющих хотя бы один объект инфраструктуры в радиусе radius (от 0 до 1)."""
    with_counts = count_within_radius(houses_gdf, objects_gdf, radius)
    total = len(with_counts)
    if total == 0:
        return 0.0
    served = (with_counts["count_within_radius"] > 0).sum()
    ratio = served / total
    logger.info(f"Доля обслуженных домов: {ratio:.2%} ({served} из {total})")
    return ratio
