import pandas as pd
import os
from sqlalchemy import create_engine
from scripts.utils_logger import get_logger

logger = get_logger(__name__)

def load_inventory():
    df = pd.read_csv("inventory_clean.csv")
    db_url = os.getenv("DB_URL", "postgresql://user:password@localhost:5432/autoparts")
    engine = create_engine(db_url)

    df.to_sql("staging_inventory", engine, if_exists="replace", index=False)
    logger.info(f"Loaded {len(df)} rows into staging_inventory table.")

if __name__ == "__main__":
    load_inventory()
