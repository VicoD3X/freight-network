from __future__ import annotations

from pathlib import Path

import pandas as pd

from freight_network.config import REQUIRED_COLUMNS


def load_routes(path: str | Path) -> pd.DataFrame:
    """Load and validate the synthetic freight routes dataset."""
    routes = pd.read_csv(path)
    missing = REQUIRED_COLUMNS.difference(routes.columns)
    if missing:
        missing_list = ", ".join(sorted(missing))
        raise ValueError(f"Missing required columns: {missing_list}")

    numeric_columns = ["flights_per_week", "cargo_tons", "avg_delay_minutes", "distance_km"]
    for column in numeric_columns:
        routes[column] = pd.to_numeric(routes[column], errors="coerce")

    if routes[numeric_columns].isna().any().any():
        raise ValueError("Numeric route columns contain invalid values.")

    return routes

