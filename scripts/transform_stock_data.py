import pandas as pd
from scripts.utils_logger import get_logger

logger = get_logger(__name__)

def transform_inventory():
    df = pd.read_csv("inventory_raw.csv")

    df["price"] = df["price"].astype(float)
    df["stock_qty"] = df["stock_qty"].fillna(0).astype(int)
    df["sku"] = df["sku"].str.strip().str.upper()

    df.drop_duplicates(subset=["sku"], inplace=True)
    df.to_csv("inventory_clean.csv", index=False)
    logger.info(f"Transformed and cleaned {len(df)} records.")
    return df

if __name__ == "__main__":
    transform_inventory()
