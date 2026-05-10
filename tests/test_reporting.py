import json

import pandas as pd

from freight_network.build_graph import build_freight_graph
from freight_network.reporting import build_report, export_json, export_markdown


def test_report_contains_expected_sections(tmp_path):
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
                "cargo_tons": 20,
                "avg_delay_minutes": 0,
                "distance_km": 100,
            },
        ]
    )
    graph = build_freight_graph(routes)
    report = build_report(graph, routes)

    assert set(
        [
            "metadata",
            "graph_summary",
            "top_airports_by_cargo",
            "top_routes_by_cargo",
            "communities",
            "resilience",
            "limitations",
        ]
    ).issubset(report)

    json_path = tmp_path / "report.json"
    md_path = tmp_path / "report.md"
    export_json(report, json_path)
    export_markdown(report, md_path)

    assert json.loads(json_path.read_text(encoding="utf-8"))["metadata"]["project"] == "Freight Network"
    assert "Freight Network" in md_path.read_text(encoding="utf-8")

