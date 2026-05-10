from __future__ import annotations

import networkx as nx


def largest_component_size(graph: nx.Graph) -> int:
    """Return the size of the largest connected component."""
    if graph.number_of_nodes() == 0:
        return 0
    return max(len(component) for component in nx.connected_components(graph))


def hub_removal_impact(graph: nx.DiGraph, hub: str) -> dict[str, int | str]:
    """Compare undirected connectivity before and after removing a hub."""
    if hub not in graph:
        raise ValueError(f"Unknown hub: {hub}")

    before = graph.to_undirected()
    after_graph = graph.copy()
    after_graph.remove_node(hub)
    after = after_graph.to_undirected()

    return {
        "removed_hub": hub,
        "components_before": nx.number_connected_components(before),
        "components_after": nx.number_connected_components(after) if after.number_of_nodes() else 0,
        "largest_component_before": largest_component_size(before),
        "largest_component_after": largest_component_size(after),
        "nodes_before": graph.number_of_nodes(),
        "nodes_after": after_graph.number_of_nodes(),
        "edges_before": graph.number_of_edges(),
        "edges_after": after_graph.number_of_edges(),
    }

