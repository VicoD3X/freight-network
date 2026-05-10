from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def main() -> None:
    from freight_network.build_graph import build_freight_graph
    from freight_network.config import (
        DATA_PATH,
        GRAPH_IMAGE_PATH,
        REPORT_JSON_PATH,
        REPORT_MARKDOWN_PATH,
    )
    from freight_network.loaders import load_routes
    from freight_network.reporting import build_report, export_json, export_markdown
    from freight_network.visualization import save_graph_overview

    routes = load_routes(DATA_PATH)
    graph = build_freight_graph(routes)
    report = build_report(graph, routes)

    export_json(report, REPORT_JSON_PATH)
    export_markdown(report, REPORT_MARKDOWN_PATH)
    save_graph_overview(graph, GRAPH_IMAGE_PATH)

    print(f"Rapport JSON généré : {REPORT_JSON_PATH}")
    print(f"Rapport Markdown généré : {REPORT_MARKDOWN_PATH}")
    print(f"Visualisation générée : {GRAPH_IMAGE_PATH}")


if __name__ == "__main__":
    main()
