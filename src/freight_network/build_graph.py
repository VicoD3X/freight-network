from __future__ import annotations

import networkx as nx
import pandas as pd


def build_freight_graph(routes: pd.DataFrame) -> nx.DiGraph:
    """Build a directed weighted graph from freight route rows."""
    graph = nx.DiGraph()

    for row in routes.itertuples(index=False):
        graph.add_node(row.origin, country=row.origin_country)
        graph.add_node(row.destination, country=row.destination_country)
        graph.add_edge(
            row.origin,
            row.destination,
            region=row.region,
            flights_per_week=float(row.flights_per_week),
            cargo_tons=float(row.cargo_tons),
            avg_delay_minutes=float(row.avg_delay_minutes),
            distance_km=float(row.distance_km),
            weight=float(row.cargo_tons),
        )

    return graph


def graph_summary(graph: nx.DiGraph) -> dict[str, int | bool]:
    """Return basic graph size and connectivity indicators."""
    undirected = graph.to_undirected()
    return {
        "nodes": graph.number_of_nodes(),
        "edges": graph.number_of_edges(),
        "is_weakly_connected": nx.is_weakly_connected(graph) if graph.number_of_nodes() else False,
        "connected_components": nx.number_connected_components(undirected),
    }

