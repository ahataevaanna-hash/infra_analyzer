import geopandas as gpd
from loguru import logger

from ..core.geometry import create_buffer, ensure_metric_crs
from ..exceptions import CRSMismatchError, EmptyDataError


def count_within_radius(
    houses_gdf: gpd.GeoDataFrame, objects_gdf: gpd.GeoDataFrame, radius: float
) -> gpd.GeoDataFrame:
    """
    For each house, returns the number of infrastructure objects within the radius (meters).
    Returns a copy of houses_gdf with an added column 'count_within_radius'.
    """
    if houses_gdf.empty or objects_gdf.empty:
        raise EmptyDataError("One of the input GeoDataFrames is empty")
    if houses_gdf.crs != objects_gdf.crs:
        raise CRSMismatchError(
            f"CRS of houses {houses_gdf.crs} != CRS of objects {objects_gdf.crs}"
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
        f"Counted infrastructure objects within radius {radius} m for {len(result)} houses"
    )
    return result


def unserved_objects(
    houses_gdf: gpd.GeoDataFrame, objects_gdf: gpd.GeoDataFrame, radius: float
) -> gpd.GeoDataFrame:
    """Returns houses that have no infrastructure objects within the radius."""
    with_counts = count_within_radius(houses_gdf, objects_gdf, radius)
    unserved = with_counts[with_counts["count_within_radius"] == 0].copy()
    logger.info(f"Found {len(unserved)} unserved houses")
    return unserved


def accessibility_ratio(
    houses_gdf: gpd.GeoDataFrame, objects_gdf: gpd.GeoDataFrame, radius: float
) -> float:
    """The proportion of houses that have at least one infrastructure object within the radius (0 to 1)."""
    with_counts = count_within_radius(houses_gdf, objects_gdf, radius)
    total = len(with_counts)
    if total == 0:
        return 0.0
    served = (with_counts["count_within_radius"] > 0).sum()
    ratio = served / total
    logger.info(f"Share of served houses: {ratio:.2%} ({served} out of {total})")
    return ratio
