import pandas as pd

df = pd.read_parquet(
    "../output/orders_clean.parquet"
)

print("\nDATA QUALITY REPORT\n")

print("Rows:", len(df))

print(
"Null order IDs:",
df["order_id"].isnull().sum()
)

print(
"Duplicate rows:",
df.duplicated().sum()
)

assert len(df) > 0

assert (
df["order_id"]
.isnull()
.sum()
== 0
)

print("\nQUALITY CHECK PASSED") 