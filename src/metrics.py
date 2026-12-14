import itertools


def shapley_contributions(annual):
    base = {
        "Sessions": annual.loc[2013, "sessions"],
        "CVR": annual.loc[2013, "cvr"],
        "AOV": annual.loc[2013, "aov"],
    }
    current = {
        "Sessions": annual.loc[2014, "sessions"],
        "CVR": annual.loc[2014, "cvr"],
        "AOV": annual.loc[2014, "aov"],
    }

    def revenue(values):
        return values["Sessions"] * values["CVR"] * values["AOV"]

    contributions = {key: 0.0 for key in base}
    permutations = list(itertools.permutations(base))
    for permutation in permutations:
        state = base.copy()
        prior = revenue(state)
        for key in permutation:
            state[key] = current[key]
            updated = revenue(state)
            contributions[key] += updated - prior
            prior = updated
    contributions = {key: value / len(permutations) for key, value in contributions.items()}
    total = sum(contributions.values())
    shares = {key: value / total for key, value in contributions.items()}
    return contributions, shares
