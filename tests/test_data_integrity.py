import numpy as np

from src.data_loader import TABLE_KEYS, load_tables


def test_primary_keys_and_order_item_totals():
    tables = dict(zip(TABLE_KEYS, load_tables(*TABLE_KEYS), strict=True))
    for name, key in TABLE_KEYS.items():
        assert tables[name][key].is_unique, f"Duplicate primary keys in {name}"
        assert tables[name][key].notna().all(), f"Missing primary keys in {name}"

    item_totals = tables["order_items"].groupby("order_id").agg(
        item_count=("order_item_id", "size"),
        revenue=("price_usd", "sum"),
        cost=("cogs_usd", "sum"),
    )
    orders = tables["orders"].join(item_totals, on="order_id", validate="one_to_one")
    assert orders["items_purchased"].eq(orders["item_count"]).all()
    np.testing.assert_allclose(orders["price_usd"], orders["revenue"], atol=0.005, rtol=0, equal_nan=False)
    np.testing.assert_allclose(orders["cogs_usd"], orders["cost"], atol=0.005, rtol=0, equal_nan=False)
