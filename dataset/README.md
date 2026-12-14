# Data

Open the [Fuzzy Factory E-Commerce and Marketing Database on Kaggle](https://www.kaggle.com/datasets/sonalisingh1411/fuzzy-factory-e-commerce-and-marketing-database), select **Download**, and extract the archive. Create `dataset/raw/` in the repository and place the six CSVs directly in it using these filenames:

- `orders.csv`
- `order_items.csv`
- `order_item_refunds.csv`
- `products.csv`
- `website_pageviews.csv`
- `website_sessions.csv`

The files cover website activity from March 2012 through March 2015. See the [data dictionary](../docs/data_dictionary.md) for the keys and timestamps.

Run [`data_cleaning.ipynb`](../notebooks/data_cleaning.ipynb) to create `dataset/processed/` and write the cleaned CSVs before running the analysis notebook or regenerating the report figures.
