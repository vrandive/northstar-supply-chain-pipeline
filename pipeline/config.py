
RAW_DATA_PATH = "data/raw/orders.csv"
PROCESSED_DATA_PATH = "data/processed/valid_orders.csv"
ERROR_DATA_PATH = "data/errors/invalid_orders.csv"
UNIT_PRICE = 12.50


if float(UNIT_PRICE) <= 0:
    raise ValueError("Invalid unit price")
