# src/infra_analyzer/exceptions.py


class EmptyDataError(Exception):
    """Выбрасывается, если входной GeoDataFrame пуст."""

    pass


class CRSMismatchError(Exception):
    """Выбрасывается, если CRS объектов и домов не совпадают."""

    pass


class InvalidRadiusError(Exception):
    """Выбрасывается, если радиус отрицательный или нулевой."""

    pass
