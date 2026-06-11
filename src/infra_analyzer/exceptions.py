# src/infra_analyzer/exceptions.py


class EmptyDataError(Exception):
    """Raised when an input GeoDataFrame is empty."""

    pass


class CRSMismatchError(Exception):
    """Raised when CRS of objects and houses do not match."""

    pass


class InvalidRadiusError(Exception):
    """Raised when the radius is negative or zero."""

    pass
