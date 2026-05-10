from __future__ import annotations

import networkx as nx
import pandas as pd


def pagerank_power_iteration(
    graph: nx.DiGraph,
    weight: str = "cargo_tons",
    alpha: float = 0.85,
    max_iter: int = 100,
    tol: float = 1.0e-6,
) -> dict[str, float]:
    """Compute a lightweight weighted PageRank without requiring SciPy."""
    nodes = list(graph.nodes)
    if not nodes:
        return {}

    node_count = len(nodes)
    scores = {node: 1.0 / node_count for node in nodes}
    out_weight = {
        node: sum(data.get(weight, 1.0) for _, _, data in graph.out_edges(node, data=True))
        for node in nodes
    }

    for _ in range(max_iter):
        dangling_score = sum(scores[node] for node in nodes if out_weight[node] == 0)
        next_scores = {
            node: (1.0 - alpha) / node_count + alpha * dangling_score / node_count
            for node in nodes
        }

        for origin, destination, data in graph.edges(data=True):
            if out_weight[origin] == 0:
                continue
            edge_weight = data.get(weight, 1.0)
            next_scores[destination] += alpha * scores[origin] * edge_weight / out_weight[origin]

        diff = sum(abs(next_scores[node] - scores[node]) for node in nodes)
        scores = next_scores
        if diff < node_count * tol:
            break

    return scores


def weighted_degree(graph: nx.DiGraph, weight: str = "cargo_tons") -> dict[str, float]:
    """Compute weighted degree for each airport using inbound and outbound edges."""
    return dict(graph.degree(weight=weight))


def compute_airport_metrics(graph: nx.DiGraph) -> pd.DataFrame:
    """Compute core NetworkX metrics for airport nodes."""
    degree = nx.degree_centrality(graph)
    in_degree = dict(graph.in_degree())
    out_degree = dict(graph.out_degree())
    weighted = weighted_degree(graph)
    betweenness = nx.betweenness_centrality(graph, weight="distance_km", normalized=True)
    pagerank = pagerank_power_iteration(graph, weight="cargo_tons")

    rows = []
    for node in graph.nodes:
        rows.append(
            {
                "airport": node,
                "degree_centrality": degree[node],
                "in_degree": in_degree[node],
                "out_degree": out_degree[node],
                "weighted_degree_cargo_tons": weighted[node],
                "betweenness_centrality": betweenness[node],
                "pagerank": pagerank[node],
            }
        )

    return pd.DataFrame(rows).sort_values(
        by=["weighted_degree_cargo_tons", "betweenness_centrality"],
        ascending=[False, False],
    )


def top_routes_by_volume(graph: nx.DiGraph, limit: int = 10) -> pd.DataFrame:
    """Return the busiest cargo routes by synthetic volume."""
    rows = []
    for origin, destination, data in graph.edges(data=True):
        rows.append(
            {
                "origin": origin,
                "destination": destination,
                "cargo_tons": data["cargo_tons"],
                "flights_per_week": data["flights_per_week"],
                "avg_delay_minutes": data["avg_delay_minutes"],
                "region": data["region"],
            }
        )

    return pd.DataFrame(rows).sort_values("cargo_tons", ascending=False).head(limit)
