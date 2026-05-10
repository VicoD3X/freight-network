from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx


def save_graph_overview(graph: nx.DiGraph, path: str | Path) -> None:
    """Save a simple static overview of the freight graph."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(12, 8))
    positions = nx.spring_layout(graph, seed=42, weight="cargo_tons")
    cargo_values = [graph[u][v]["cargo_tons"] for u, v in graph.edges]
    max_cargo = max(cargo_values) if cargo_values else 1
    edge_widths = [1 + 4 * value / max_cargo for value in cargo_values]

    nx.draw_networkx_nodes(
        graph,
        positions,
        node_color="#093C5D",
        node_size=650,
        alpha=0.95,
    )
    nx.draw_networkx_edges(
        graph,
        positions,
        arrows=True,
        arrowstyle="-|>",
        arrowsize=12,
        width=edge_widths,
        edge_color="#6A8FA8",
        alpha=0.42,
    )
    nx.draw_networkx_labels(
        graph,
        positions,
        font_size=8,
        font_color="white",
        font_weight="bold",
    )

    plt.title("Freight Network - réseau synthétique de routes cargo", fontsize=14)
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()

