# Maven Fuzzy Factory · Product & Growth Analytics

This portfolio project investigates what drove FY2014 growth, where conversion broke down, how basket expansion increased AOV, and which actions management should prioritize.

## Main findings

- Gross revenue increased from $393K to $1.08M. Sessions contributed 71.4% of the increase.
- Paid Search supplied 67.5% of incremental sessions.
- Listing-to-Product improved, while Mr. Fuzzy Product-to-Cart remained at 42.80% on 79,244 FY2014 product sessions.
- AOV increased from $52.81 to $63.80 as items per order rose.
- Mr. Fuzzy's August-September 2014 item refund rate reached 13.51%.

See the [metric dictionary](docs/metric_dictionary.md) for definitions and the [analysis outline](docs/analysis_outline.md) for a guide to the notebook.

## Reproduce

Download the six source CSVs and place them in `dataset/raw/` before running the notebooks or tests. See the [data setup instructions](dataset/README.md) for the source and filenames.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter lab
```

1. Open and run [data cleaning](notebooks/data_cleaning.ipynb) from top to bottom in JupyterLab. It reads the six source CSVs in `dataset/raw/` and writes cleaned tables to `dataset/processed/`.
2. Run the [analysis notebook](notebooks/analysis.ipynb) using the cleaned tables. To regenerate the four report figures, run `python reports/generate_charts.py` after data cleaning.

Run `python -m pytest` from the project root to check data integrity, funnel ordering, and revenue decomposition.
