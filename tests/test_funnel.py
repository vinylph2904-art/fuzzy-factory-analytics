from src.data_loader import load_tables
from src.funnel import ordered_funnel


def test_ordered_funnel_sequence():
    sessions, pageviews = load_tables("website_sessions", "website_pageviews")
    funnel = ordered_funnel(sessions, pageviews)
    pairs = [
        ("landing_at", "listing_at"),
        ("listing_at", "product_at"),
        ("product_at", "cart_at"),
        ("cart_at", "shipping_at"),
        ("shipping_at", "billing_at"),
        ("billing_at", "purchase_at"),
    ]
    for previous, current in pairs:
        rows = funnel[current].notna()
        assert funnel.loc[rows, current].ge(funnel.loc[rows, previous]).all()
