from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "freight_routes.csv"
REPORTS_DIR = PROJECT_ROOT / "reports"
REPORT_JSON_PATH = REPORTS_DIR / "freight_network_report.json"
REPORT_MARKDOWN_PATH = REPORTS_DIR / "freight_network_report.md"
GRAPH_IMAGE_PATH = REPORTS_DIR / "freight_network_overview.png"

REQUIRED_COLUMNS = {
    "origin",
    "destination",
    "origin_country",
    "destination_country",
    "region",
    "flights_per_week",
    "cargo_tons",
    "avg_delay_minutes",
    "distance_km",
}

