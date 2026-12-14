from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "dataset" / "raw"
TABLE_KEYS = {
    "website_sessions": "website_session_id",
    "website_pageviews": "website_pageview_id",
    "orders": "order_id",
    "order_items": "order_item_id",
    "order_item_refunds": "order_item_refund_id",
    "products": "product_id",
}


def load_tables(*names):
    """Read requested source tables and parse timestamps strictly."""
    tables = []
    for name in names:
        frame = pd.read_csv(RAW / f"{name}.csv")
        frame["created_at"] = pd.to_datetime(frame["created_at"], errors="raise")
        tables.append(frame)
    return tuple(tables)
