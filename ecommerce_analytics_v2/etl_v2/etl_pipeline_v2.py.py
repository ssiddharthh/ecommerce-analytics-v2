import pandas as pd
import numpy as np
from pathlib import Path

# ----------------------------
# Base directories
# ----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw_v2"
OUT_DIR = BASE_DIR / "data" / "processed_v2"

OUT_DIR.mkdir(parents=True, exist_ok=True)

# ----------------------------
# Load raw data
# ----------------------------
customers = pd.read_csv(RAW_DIR / "C:/Users/intel/Desktop/ecommerce_analytics_v2/data/raw_v2/customers_v2.csv.txt")
orders = pd.read_csv(RAW_DIR / "C:/Users/intel/Desktop/ecommerce_analytics_v2/data/raw_v2/orders_v2.csv.txt")
products = pd.read_csv(RAW_DIR / "C:/Users/intel/Desktop/ecommerce_analytics_v2/data/raw_v2/products_v2.csv.txt")
regions = pd.read_csv(RAW_DIR / "C:/Users/intel/Desktop/ecommerce_analytics_v2/data/raw_v2/regions_v2.csv.txt")

print("✅ Raw data loaded successfully")

# ----------------------------
# Clean & standardize
# ----------------------------

# Dates (mixed formats handled safely)
customers["signup_date"] = pd.to_datetime(customers["signup_date"], errors="coerce")
orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce", dayfirst=True)
orders["order_date"] = orders["order_date"].where(
    orders["order_date"].notna(), pd.NaT
)
# Numeric cleanup
orders["quantity"] = pd.to_numeric(orders["quantity"], errors="coerce").fillna(1).astype(int)
orders["discount"] = pd.to_numeric(orders["discount"], errors="coerce").fillna(0)

products["cost_price"] = pd.to_numeric(products["cost_price"], errors="coerce")
products["selling_price"] = pd.to_numeric(products["selling_price"], errors="coerce")

# Regions cleanup (drop bad blank state rows)
regions = regions.dropna(subset=["state"])

# ----------------------------
# Join orders + products
# ----------------------------
order_product = orders.merge(products, on="product_id", how="left")

# ----------------------------
# Metrics
# ----------------------------
order_product["revenue"] = (
    order_product["quantity"]
    * order_product["selling_price"]
    * (1 - order_product["discount"])
)

order_product["cost"] = (
    order_product["quantity"]
    * order_product["cost_price"]
)

order_product["profit"] = order_product["revenue"] - order_product["cost"]

order_product["profit_margin"] = np.where(
    order_product["revenue"] > 0,
    order_product["profit"] / order_product["revenue"],
    0
)

order_product["order_month"] = order_product["order_date"].dt.month
order_product["order_year"] = order_product["order_date"].dt.year
order_product["order_month"] = (
    order_product["order_month"].fillna(0).astype(int)
)

order_product["order_year"] = (
    order_product["order_year"].fillna(0).astype(int)
)
# ----------------------------
# Join customers
# ----------------------------
final_df = order_product.merge(customers, on="customer_id", how="left")

# ----------------------------
# Join regions
# ----------------------------
final_df = final_df.merge(regions, on="state", how="left")
final_df["region"] = final_df["region"].fillna("Unknown")

# ----------------------------
# Data quality checks
# ----------------------------
print("\n🔎 Data Quality Checks")
print(final_df.isnull().sum())

print("\n❗ Negative profit rows")
print(final_df[final_df["profit"] < 0][["order_id", "product_id", "profit"]])


# -------------------------------
# Force column order for MySQL load
# -------------------------------
final_df = final_df[[
    "order_id",
    "order_date",
    "customer_id",
    "product_id",
    "quantity",
    "discount",
    "payment_mode",
    "product_name",
    "category",
    "subcategory",
    "cost_price",
    "selling_price",
    "revenue",
    "cost",
    "profit",
    "profit_margin",
    "order_month",
    "order_year",
    "customer_name",
    "email",
    "city",
    "state",
    "country",
    "signup_date",
    "region"
]]

# ----------------------------
# Save outputs
# ----------------------------
final_df.to_csv(OUT_DIR / "fact_orders_v2.csv", index=False)
customers.to_csv(OUT_DIR / "dim_customers_v2.csv", index=False)
products.to_csv(OUT_DIR / "dim_products_v2.csv", index=False)

print("\n✅ ETL v2 pipeline completed successfully")
print("📁 Output files written to: data/processed_v2/")
