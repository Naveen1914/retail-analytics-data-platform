import pandas as pd

df = pd.read_parquet(
"../output/orders_clean.parquet"
)

summary = (
df.groupby(
"order_status"
)
.size()
.reset_index(
name="total_orders"
)
)

summary.to_csv(
"../output/order_summary.csv",
index=False
)

print(summary)

print(
"\nAggregation Complete"
)