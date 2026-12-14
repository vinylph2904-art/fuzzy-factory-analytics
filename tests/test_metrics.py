import numpy as np
import pandas as pd

from src.metrics import shapley_contributions


def test_shapley_reconciles_revenue_change():
    annual = pd.DataFrame(
        {"sessions": [112781, 233422], "cvr": [0.0660, 0.0722], "aov": [52.81, 63.80]},
        index=[2013, 2014],
    )
    contributions, _ = shapley_contributions(annual)
    revenue_change = np.prod(annual.loc[2014]) - np.prod(annual.loc[2013])
    assert np.isclose(sum(contributions.values()), revenue_change)
