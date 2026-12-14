"""Generate the four report figures. Run with Python from any directory."""

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPORT = Path(__file__).resolve().parent
sys.path.insert(0, str(REPORT.parent))

from src.funnel import PRODUCT_MAP, ordered_funnel
from src.metrics import shapley_contributions

DATA = REPORT.parent / "dataset" / "processed"
IMAGES = REPORT / "images"
BLUE, GRAY, LIGHT = "#17677c", "#8795a0", "#c4ccd2"
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.labelcolor": "#425466",
                     "text.color": "#172b38", "axes.spines.top": False,
                     "axes.spines.right": False})


def format_value(value):
    return f"{value:,.1f}"


def load(name, columns):
    df = pd.read_csv(DATA / f"{name}.csv", usecols=["created_at", *columns],
                     parse_dates=["created_at"])
    return df[df.created_at.dt.year.isin([2013, 2014])]


def figure(title):
    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    ax.set_title(title, loc="center", weight="bold", pad=17)
    ax.spines[["left", "bottom"]].set_color(LIGHT)
    ax.tick_params(length=0, pad=7)
    return fig, ax


def save(fig, name):
    fig.tight_layout(pad=1.5)
    fig.savefig(IMAGES / f"{name}.png", dpi=200, facecolor="white")
    plt.close(fig)


def revenue_bridge(orders, sessions):
    annual = orders.groupby(orders.created_at.dt.year).price_usd.agg(revenue="sum", orders="size")
    annual["sessions"] = sessions.groupby(sessions.created_at.dt.year).size()
    annual["cvr"] = annual["orders"] / annual["sessions"]
    annual["aov"] = annual["revenue"] / annual["orders"]
    contributions, _ = shapley_contributions(annual)
    changes = np.array([contributions[name] for name in ("Sessions", "CVR", "AOV")])
    start, end = annual.loc[[2013, 2014], "revenue"]
    assert np.isclose(start + changes.sum(), end)
    values = np.array([start, *changes, end]) / 1000
    levels = np.cumsum(values[:4])
    bottoms = [0, *levels[:3], 0]
    fig, ax = figure(f"More sessions accounted for {format_value(changes[0] / changes.sum() * 100)}% of revenue growth")
    ax.bar(range(5), values, bottom=bottoms, width=.58,
           color=[GRAY, BLUE, LIGHT, LIGHT, GRAY])
    for i, level in enumerate(levels):
        ax.hlines(level, i + .29, i + .71, color=GRAY, linewidth=1)
    for i, (value, bottom) in enumerate(zip(values, bottoms)):
        ax.text(i, value + bottom + 22, ("+" if 0 < i < 4 else "") + format_value(value), ha="center")
    ax.set(ylim=(0, 1220), ylabel="Revenue (USD thousands)")
    ax.set_xticks(range(5), ["FY2013", "Sessions", "CVR", "AOV", "FY2014"])
    save(fig, "01_revenue_growth_bridge")


def channel_growth(sessions):
    counts = sessions.groupby(["traffic_channel", sessions.created_at.dt.year]).size().unstack(fill_value=0)
    growth = counts[2014] - counts[2013]
    share = (100 * growth / growth.sum()).sort_values()
    fig, ax = figure(f"Paid Search drove {format_value(share['Paid Search'])}% of session growth")
    ax.barh(share.index, share, color=[BLUE if x == "Paid Search" else LIGHT for x in share.index])
    for i, value in enumerate(share):
        ax.text(value + 1, i, f"{format_value(value)}%", va="center")
    ax.set(xlim=(0, 78), xlabel="Share of incremental sessions, FY2013 to FY2014 (%)")
    save(fig, "02_channel_session_growth")


def product_to_cart(sessions, pageviews):
    names = list(PRODUCT_MAP.values())
    funnel = ordered_funnel(sessions, pageviews)
    rates = funnel.loc[funnel["reached_product"]].groupby(["product", "year"])["reached_cart"].mean()
    rates = rates.unstack().reindex(index=names, columns=[2013, 2014]).mul(100).round(2)
    fy13, fy14 = rates.to_numpy().T
    pos = np.arange(len(names))
    fig, ax = figure("Mr. Fuzzy had a lower add-to-cart rate than Love Bear")
    ax.barh(pos - .16, fy13, height=.28, color=LIGHT, label="FY2013")
    ax.barh(pos + .16, fy14, height=.28, color=[BLUE, GRAY, GRAY, GRAY], label="FY2014")
    for i, value in enumerate(fy14):
        ax.text(value - 1 if i == 0 else value + 1, i + .16, f"{format_value(value)}%",
                va="center", ha="right" if i == 0 else "left",
                color="white" if i == 0 else "#172b38")
    ax.vlines(45, .02, .34, color=BLUE, linestyles="dashed")
    ax.text(51, .48, "Test target: 45%", color=BLUE, fontsize=9)
    ax.text(1, 3 - .16, "No FY2013 data", va="center", fontsize=9)
    ax.set(yticks=pos, yticklabels=names, xlim=(0, 78), xlabel="Product-to-cart rate (%)")
    ax.invert_yaxis()
    ax.legend(loc="upper right", frameon=False)
    save(fig, "03_product_to_cart")


def attach_rate(items):
    month = items.created_at.dt.to_period("M")
    attached = items.groupby([month, "order_id"]).is_primary_item.min().eq(0)
    rate = (100 * attached.groupby(level=0).mean()).sort_index()
    fig, ax = figure("Cross-sell attach rate rose to 32.0% in February 2014")
    x = np.arange(len(rate))
    ax.plot(x, rate.values, color=GRAY, linewidth=2)
    marks = [rate.index.get_loc(pd.Period(m)) for m in ["2014-01", "2014-02"]]
    ax.plot(marks, rate.iloc[marks], "o-", color=BLUE, linewidth=3)
    for i, offset in zip(marks, [(-9, 8), (6, 12)]):
        ax.annotate(f"{format_value(rate.iloc[i])}%", (i, rate.iloc[i]),
                    xytext=offset, textcoords="offset points", color=BLUE,
                    ha="right" if i == marks[0] else "left")
    ax.set_xticks([0, 6, 12, 18, 23], ["Jan 2013", "Jul 2013", "Jan 2014", "Jul 2014", "Dec 2014"])
    ax.set(ylim=(0, 43), ylabel="Orders with an add-on (%)")
    feb = marks[-1]
    ax.annotate("That month, Mini Bear accounted\nfor about 62% of add-on items.",
                (feb, rate.iloc[feb]), xytext=(feb - 2, 37),
                ha="right", va="center", fontsize=9, color=BLUE,
                arrowprops={"arrowstyle": "-", "color": BLUE, "lw": 1})
    save(fig, "04_cross_sell_attach_rate")


if __name__ == "__main__":
    IMAGES.mkdir(parents=True, exist_ok=True)
    sessions = load("website_sessions", ["website_session_id", "traffic_channel"])
    pageviews = pd.read_csv(
        DATA / "website_pageviews.csv",
        usecols=["website_session_id", "website_pageview_id", "created_at", "pageview_url"],
        parse_dates=["created_at"],
    )
    revenue_bridge(load("orders", ["price_usd"]), sessions)
    channel_growth(sessions)
    product_to_cart(sessions, pageviews)
    attach_rate(load("order_items", ["order_id", "is_primary_item"]))
