import pandas as pd

from freight_network.build_graph import build_freight_graph, graph_summary


def test_build_freight_graph_creates_directed_weighted_edges():
    routes = pd.DataFrame(
        [
            {
                "origin": "CDG",
                "destination": "FRA",
                "origin_country": "France",
                "destination_country": "Germany",
                "region": "Europe",
                "flights_per_week": 18,
                "cargo_tons": 420,
                "avg_delay_minutes": 12,
                "distance_km": 450,
            }
        ]
    )

    graph = build_freight_graph(routes)

    assert graph.is_directed()
    assert graph.number_of_nodes() == 2
    assert graph.number_of_edges() == 1
    assert graph["CDG"]["FRA"]["cargo_tons"] == 420
    assert graph["CDG"]["FRA"]["weight"] == 420


def test_graph_summary_counts_components():
    routes = pd.DataFrame(
        [
            {
                "origin": "A",
                "destination": "B",
                "origin_country": "X",
                "destination_country": "Y",
                "region": "R",
                "flights_per_week": 1,
                "cargo_tons": 10,
                "avg_delay_minutes": 0,
                "distance_km": 100,
            },
            {
                "origin": "C",
                "destination": "D",
                "origin_country": "X",
                "destination_country": "Y",
                "region": "R",
                "flights_per_week": 1,
                "cargo_tons": 10,
                "avg_delay_minutes": 0,
                "distance_km": 100,
            },
        ]
    )

    graph = build_freight_graph(routes)
    summary = graph_summary(graph)

    assert summary["nodes"] == 4
    assert summary["edges"] == 2
    assert summary["connected_components"] == 2

