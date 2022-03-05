import pandas as pd
from scripts.utils_logger import get_logger

logger = get_logger(__name__)

def generate_report():
    df = pd.read_csv("inventory_clean.csv")
    low_stock = df[df["stock_qty"] < 10]
    avg_price = df["price"].mean()

    summary = {
        "total_skus": len(df),
        "low_stock_items": len(low_stock),
        "avg_price": round(avg_price, 2)
    }

    pd.DataFrame([summary]).to_csv("out/inventory_summary.csv", index=False)
    logger.info(f"Report generated. Low stock: {summary['low_stock_items']}, avg price: {summary['avg_price']}")
    return summary

if __name__ == "__main__":
    generate_report()
