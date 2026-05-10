from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def main() -> None:
    from freight_network.build_graph import build_freight_graph
    from freight_network.communities import detect_communities
    from freight_network.config import (
        CENTRALITY_IMAGE_PATH,
        COMMUNITY_IMAGE_PATH,
        DATA_PATH,
        GRAPH_IMAGE_PATH,
        REPORT_JSON_PATH,
        REPORT_MARKDOWN_PATH,
        RESILIENCE_IMAGE_PATH,
        TOP_HUBS_IMAGE_PATH,
        TOP_ROUTES_IMAGE_PATH,
    )
    from freight_network.loaders import load_routes
    from freight_network.reporting import build_report, export_json, export_markdown
    from freight_network.visualization import (
        save_centrality_comparison,
        save_community_graph,
        save_graph_overview,
        save_resilience_impact,
        save_top_hubs_chart,
        save_top_routes_chart,
    )

    routes = load_routes(DATA_PATH)
    graph = build_freight_graph(routes)
    report = build_report(graph, routes)
    communities = detect_communities(graph)

    export_json(report, REPORT_JSON_PATH)
    export_markdown(report, REPORT_MARKDOWN_PATH)
    save_graph_overview(graph, GRAPH_IMAGE_PATH)
    save_community_graph(graph, communities, COMMUNITY_IMAGE_PATH)
    save_top_hubs_chart(report, TOP_HUBS_IMAGE_PATH)
    save_top_routes_chart(report, TOP_ROUTES_IMAGE_PATH)
    save_centrality_comparison(report, CENTRALITY_IMAGE_PATH)
    save_resilience_impact(report, RESILIENCE_IMAGE_PATH)

    print(f"Rapport JSON genere : {REPORT_JSON_PATH}")
    print(f"Rapport Markdown genere : {REPORT_MARKDOWN_PATH}")
    print(f"Visualisations generees dans : {GRAPH_IMAGE_PATH.parent}")


if __name__ == "__main__":
    main()
