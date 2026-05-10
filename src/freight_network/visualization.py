from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd


BASE_BLUE = "#093C5D"
SOFT_BLUE = "#6A8FA8"
GRID = "#D9E2E7"
ACCENT = "#E9B44C"
AIRPORT_POSITIONS = {
    "AMS": (3.20, 57.50),
    "BOG": (-74.14, 4.70),
    "CDG": (1.50, 47.00),
    "DOH": (49.00, 19.80),
    "DXB": (61.00, 25.00),
    "EZE": (-58.54, -34.82),
    "FRA": (13.00, 52.00),
    "GRU": (-46.47, -23.43),
    "HKG": (113.00, 17.00),
    "ICN": (132.00, 40.00),
    "JFK": (-73.78, 40.64),
    "LAX": (-120.00, 31.00),
    "LHR": (-8.00, 54.00),
    "MAD": (-3.56, 40.47),
    "MIA": (-80.29, 25.79),
    "NRT": (146.00, 35.00),
    "ORD": (-87.91, 41.98),
    "PVG": (121.80, 31.14),
    "RUH": (43.00, 30.00),
    "SFO": (-124.00, 40.00),
    "SIN": (104.00, -5.00),
}


def _prepare_path(path: str | Path) -> Path:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    return output_path


def _airport_positions(graph: nx.DiGraph) -> dict[str, tuple[float, float]]:
    missing = [node for node in graph.nodes if node not in AIRPORT_POSITIONS]
    if missing:
        fallback = nx.spring_layout(graph, seed=42, weight="cargo_tons")
        return {node: tuple(position) for node, position in fallback.items()}
    return {node: AIRPORT_POSITIONS[node] for node in graph.nodes}


def save_graph_overview(graph: nx.DiGraph, path: str | Path) -> None:
    """Save a simple static overview of the freight graph."""
    path = _prepare_path(path)

    plt.figure(figsize=(12, 8))
    positions = _airport_positions(graph)
    cargo_values = [graph[u][v]["cargo_tons"] for u, v in graph.edges]
    max_cargo = max(cargo_values) if cargo_values else 1
    edge_widths = [1 + 4 * value / max_cargo for value in cargo_values]

    nx.draw_networkx_nodes(
        graph,
        positions,
        node_color=BASE_BLUE,
        node_size=560,
        alpha=0.95,
    )
    nx.draw_networkx_edges(
        graph,
        positions,
        arrows=True,
        arrowstyle="-|>",
        arrowsize=12,
        width=edge_widths,
        edge_color=SOFT_BLUE,
        alpha=0.42,
    )
    nx.draw_networkx_labels(
        graph,
        positions,
        font_size=7,
        font_color="white",
        font_weight="bold",
    )

    plt.title("Freight Network - reseau synthetique de routes cargo", fontsize=14)
    plt.axis("off")
    plt.xlim(-135, 155)
    plt.ylim(-45, 65)
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()


def save_community_graph(
    graph: nx.DiGraph,
    communities: pd.DataFrame,
    path: str | Path,
) -> None:
    """Save the graph with nodes colored by detected community."""
    path = _prepare_path(path)
    positions = _airport_positions(graph)
    community_by_airport = dict(zip(communities["airport"], communities["community"], strict=False))
    colors = [community_by_airport.get(node, 0) for node in graph.nodes]

    plt.figure(figsize=(12, 8))
    nx.draw_networkx_edges(
        graph,
        positions,
        arrows=True,
        arrowstyle="-|>",
        arrowsize=10,
        width=1.4,
        edge_color=SOFT_BLUE,
        alpha=0.32,
    )
    nx.draw_networkx_nodes(
        graph,
        positions,
        node_color=colors,
        cmap=plt.cm.Set2,
        node_size=620,
        edgecolors="white",
        linewidths=1.2,
    )
    nx.draw_networkx_labels(
        graph,
        positions,
        font_size=7,
        font_weight="bold",
        font_color="#0A1F2E",
    )
    plt.title("Communautes detectees sur le reseau synthetique", fontsize=14)
    plt.axis("off")
    plt.xlim(-135, 155)
    plt.ylim(-45, 65)
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()


def save_top_hubs_chart(report: dict, path: str | Path, limit: int = 8) -> None:
    """Save a horizontal bar chart of top airports by weighted cargo degree."""
    path = _prepare_path(path)
    hubs = pd.DataFrame(report["top_airports_by_cargo"]).head(limit).sort_values(
        "weighted_degree_cargo_tons",
    )

    plt.figure(figsize=(10, 6))
    plt.barh(hubs["airport"], hubs["weighted_degree_cargo_tons"], color=BASE_BLUE)
    plt.xlabel("Degre pondere par cargo_tons")
    plt.title("Top hubs par volume pondere")
    plt.grid(axis="x", color=GRID, linewidth=0.8)
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()


def save_top_routes_chart(report: dict, path: str | Path, limit: int = 8) -> None:
    """Save a horizontal bar chart of busiest synthetic cargo routes."""
    path = _prepare_path(path)
    routes = pd.DataFrame(report["top_routes_by_cargo"]).head(limit)
    routes["route"] = routes["origin"] + " -> " + routes["destination"]
    routes = routes.sort_values("cargo_tons")

    plt.figure(figsize=(10, 6))
    plt.barh(routes["route"], routes["cargo_tons"], color=SOFT_BLUE)
    plt.xlabel("Cargo tons synthetiques")
    plt.title("Routes cargo les plus chargees")
    plt.grid(axis="x", color=GRID, linewidth=0.8)
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()


def save_centrality_comparison(report: dict, path: str | Path) -> None:
    """Save a scatter plot comparing betweenness and PageRank."""
    path = _prepare_path(path)
    metrics = pd.DataFrame(report["top_airports_by_cargo"])
    sizes = metrics["weighted_degree_cargo_tons"] / metrics["weighted_degree_cargo_tons"].max() * 900

    plt.figure(figsize=(10, 7))
    plt.scatter(
        metrics["betweenness_centrality"],
        metrics["pagerank"],
        s=sizes,
        color=BASE_BLUE,
        alpha=0.72,
        edgecolors="white",
        linewidths=1,
    )
    for row in metrics.itertuples(index=False):
        plt.annotate(
            row.airport,
            (row.betweenness_centrality, row.pagerank),
            textcoords="offset points",
            xytext=(5, 4),
            fontsize=8,
        )

    plt.xlabel("Betweenness centrality")
    plt.ylabel("PageRank pondere")
    plt.title("Comparaison des centralites par aeroport")
    plt.grid(color=GRID, linewidth=0.8)
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()


def save_resilience_impact(report: dict, path: str | Path) -> None:
    """Save a compact before/after chart for hub removal impact."""
    path = _prepare_path(path)
    resilience = report["resilience"]
    labels = ["Composantes", "Plus grand composant", "Routes"]
    before = [
        resilience["components_before"],
        resilience["largest_component_before"],
        resilience["edges_before"],
    ]
    after = [
        resilience["components_after"],
        resilience["largest_component_after"],
        resilience["edges_after"],
    ]
    x = range(len(labels))

    plt.figure(figsize=(10, 6))
    plt.bar([value - 0.18 for value in x], before, width=0.36, label="Avant", color=BASE_BLUE)
    plt.bar([value + 0.18 for value in x], after, width=0.36, label="Apres", color=ACCENT)
    plt.xticks(list(x), labels)
    plt.ylabel("Valeur")
    plt.title(f"Impact du retrait du hub {resilience['removed_hub']}")
    plt.legend()
    plt.grid(axis="y", color=GRID, linewidth=0.8)
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()
