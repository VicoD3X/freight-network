import pandas as pd

from freight_network.build_graph import build_freight_graph
from freight_network.metrics import compute_airport_metrics, top_routes_by_volume


def _routes():
    return pd.DataFrame(
        [
            {
                "origin": "A",
                "destination": "B",
                "origin_country": "X",
                "destination_country": "Y",
                "region": "R1",
                "flights_per_week": 10,
                "cargo_tons": 100,
                "avg_delay_minutes": 5,
                "distance_km": 100,
            },
            {
                "origin": "B",
                "destination": "C",
                "origin_country": "Y",
                "destination_country": "Z",
                "region": "R2",
                "flights_per_week": 8,
                "cargo_tons": 200,
                "avg_delay_minutes": 7,
                "distance_km": 150,
            },
            {
                "origin": "A",
                "destination": "C",
                "origin_country": "X",
                "destination_country": "Z",
                "region": "R3",
                "flights_per_week": 3,
                "cargo_tons": 50,
                "avg_delay_minutes": 9,
                "distance_km": 210,
            },
        ]
    )


def test_compute_airport_metrics_contains_expected_columns():
    graph = build_freight_graph(_routes())
    metrics = compute_airport_metrics(graph)

    assert set(
        [
            "airport",
            "degree_centrality",
            "in_degree",
            "out_degree",
            "weighted_degree_cargo_tons",
            "betweenness_centrality",
            "pagerank",
        ]
    ).issubset(metrics.columns)
    assert len(metrics) == 3


def test_top_routes_by_volume_sorts_descending():
    graph = build_freight_graph(_routes())
    routes = top_routes_by_volume(graph, limit=2)

    assert routes.iloc[0]["cargo_tons"] == 200
    assert len(routes) == 2

