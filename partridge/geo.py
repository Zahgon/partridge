from typing import Dict, List

import pandas as pd

try:
    import geopandas as gpd
    from shapely.geometry import LineString, Point
except ImportError as impexc:
    print(impexc)
    print("You must install GeoPandas to use this module.")
    raise


DEFAULT_CRS = {"init": "EPSG:4326"}


def build_shapes(df: pd.DataFrame) -> gpd.GeoDataFrame:
    pass


def build_stops(df: pd.DataFrame) -> gpd.GeoDataFrame:
    pass
