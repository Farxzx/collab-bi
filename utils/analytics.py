import pandas as pd


def load_data(file_path):
    """Load sales data from a CSV file."""
    return pd.read_csv(file_path)


def get_summary(df):
    """Return basic sales summary metrics."""
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()

    return {
        "total_sales": total_sales,
        "total_profit": total_profit,
        "total_orders": total_orders,
    }