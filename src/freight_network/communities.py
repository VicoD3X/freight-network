from __future__ import annotations

import networkx as nx
import pandas as pd


def detect_communities(graph: nx.DiGraph) -> pd.DataFrame:
    """Detect communities on an undirected projection of the freight graph."""
    undirected = graph.to_undirected()
    communities = nx.algorithms.community.greedy_modularity_communities(
        undirected,
        weight="cargo_tons",
    )

    rows = []
    for community_id, nodes in enumerate(communities, start=1):
        for node in sorted(nodes):
            rows.append({"airport": node, "community": community_id})

    return pd.DataFrame(rows).sort_values(["community", "airport"])

