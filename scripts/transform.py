import pandas as pd

print("Reading CSV...")

orders = pd.read_csv(
    "../data/olist_orders_dataset.csv"
)

orders.columns = [
    c.lower()
    for c in orders.columns
]

orders = orders[[
    "order_id",
    "customer_id",
    "order_status",
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]]

orders.to_parquet(
    "../output/orders_clean.parquet",
    engine="pyarrow",
    index=False
)

print("Rows:", len(orders))
print("Done")