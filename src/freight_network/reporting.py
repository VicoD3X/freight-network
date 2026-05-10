from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

from freight_network.build_graph import graph_summary
from freight_network.communities import detect_communities
from freight_network.metrics import compute_airport_metrics, top_routes_by_volume
from freight_network.resilience import hub_removal_impact


def build_report(graph, routes: pd.DataFrame) -> dict[str, Any]:
    """Build a compact analyst-oriented report from the graph."""
    airport_metrics = compute_airport_metrics(graph)
    top_routes = top_routes_by_volume(graph, limit=10)
    communities = detect_communities(graph)
    top_hub = airport_metrics.iloc[0]["airport"]
    resilience = hub_removal_impact(graph, top_hub)

    return {
        "metadata": {
            "project": "Freight Network",
            "dataset": "synthetic_air_cargo_routes",
            "disclaimer": "Synthetic data only. The dataset does not represent real air cargo flows.",
            "route_rows": int(len(routes)),
        },
        "graph_summary": graph_summary(graph),
        "top_airports_by_cargo": airport_metrics.head(10).to_dict(orient="records"),
        "top_routes_by_cargo": top_routes.to_dict(orient="records"),
        "communities": communities.to_dict(orient="records"),
        "resilience": resilience,
        "limitations": [
            "Données synthétiques.",
            "Pas de données temporelles réelles.",
            "Pas de modélisation de capacité avion.",
            "Pas d'optimisation de routes.",
            "Analyse exploratoire uniquement.",
        ],
    }


def export_json(report: dict[str, Any], path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")


def export_markdown(report: dict[str, Any], path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    top_airports = report["top_airports_by_cargo"][:5]
    top_routes = report["top_routes_by_cargo"][:5]
    resilience = report["resilience"]

    lines = [
        "# Freight Network - Rapport d'analyse",
        "",
        "Ce rapport est généré depuis un dataset synthétique de routes de fret aérien.",
        "",
        "## Synthèse graphe",
        "",
        f"- Aéroports : {report['graph_summary']['nodes']}",
        f"- Routes : {report['graph_summary']['edges']}",
        f"- Composantes connexes : {report['graph_summary']['connected_components']}",
        "",
        "## Top hubs par volume",
        "",
        "| Aéroport | Volume pondéré | Betweenness | PageRank |",
        "|---|---:|---:|---:|",
    ]

    for row in top_airports:
        lines.append(
            "| {airport} | {weighted_degree_cargo_tons:.0f} | {betweenness_centrality:.3f} | {pagerank:.3f} |".format(
                **row,
            )
        )

    lines.extend(
        [
            "",
            "## Routes les plus chargées",
            "",
            "| Origine | Destination | Cargo tons | Vols / semaine | Région |",
            "|---|---|---:|---:|---|",
        ]
    )

    for row in top_routes:
        lines.append(
            "| {origin} | {destination} | {cargo_tons:.0f} | {flights_per_week:.0f} | {region} |".format(
                **row,
            )
        )

    lines.extend(
        [
            "",
            "## Résilience simple",
            "",
            f"- Hub retiré : {resilience['removed_hub']}",
            f"- Composantes avant / après : {resilience['components_before']} / {resilience['components_after']}",
            f"- Taille du plus grand composant avant / après : {resilience['largest_component_before']} / {resilience['largest_component_after']}",
            "",
            "## Limites",
            "",
        ]
    )
    lines.extend(f"- {limitation}" for limitation in report["limitations"])
    lines.append("")

    path.write_text("\n".join(lines), encoding="utf-8")

