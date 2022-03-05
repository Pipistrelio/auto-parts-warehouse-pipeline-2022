import os, json, pandas as pd
from scripts.utils_logger import get_logger

logger = get_logger(__name__)

def extract_inventory():
    base = os.path.join(os.path.dirname(__file__), "..", "sample_data")
    files = ["inventory_warehouse_a.json", "inventory_warehouse_b.json", "prices.json"]

    dfs = []
    for f in files:
        with open(os.path.join(base, f)) as fp:
            data = json.load(fp)
            df = pd.DataFrame(data)
            dfs.append(df)

    inventory = pd.concat(dfs, ignore_index=True)
    inventory.to_csv("inventory_raw.csv", index=False)
    logger.info(f"Extracted {len(inventory)} inventory records from all sources.")
    return inventory

if __name__ == "__main__":
    extract_inventory()
