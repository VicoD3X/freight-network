import pandas as pd
import pytest

from freight_network.build_graph import build_freight_graph
from freight_network.resilience import hub_removal_impact


def test_hub_removal_impact_reports_connectivity_change():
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
                "origin": "B",
                "destination": "C",
                "origin_country": "Y",
                "destination_country": "Z",
                "region": "R",
                "flights_per_week": 1,
                "cargo_tons": 10,
                "avg_delay_minutes": 0,
                "distance_km": 100,
            },
        ]
    )

    graph = build_freight_graph(routes)
    impact = hub_removal_impact(graph, "B")

    assert impact["removed_hub"] == "B"
    assert impact["components_after"] == 2
    assert impact["largest_component_after"] == 1


def test_hub_removal_rejects_unknown_hub():
    graph = build_freight_graph(
        pd.DataFrame(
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
                }
            ]
        )
    )

    with pytest.raises(ValueError):
        hub_removal_impact(graph, "Z")

