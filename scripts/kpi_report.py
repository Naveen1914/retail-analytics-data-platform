import pandas as pd

df = pd.read_parquet(
"../output/orders_clean.parquet"
)

total_orders = len(df)

delivered = (
df[
df["order_status"]
==
"delivered"
].shape[0]
)

delivery_rate = (
delivered
/
total_orders
) * 100

kpi = pd.DataFrame({

"metric":[
"Total Orders",
"Delivered Orders",
"Delivery Rate"
],

"value":[
total_orders,
delivered,
round(
delivery_rate,
2
)
]

})

print(kpi)

kpi.to_csv(
"../output/kpi_report.csv",
index=False
)

print(
"\nKPI Report Created"
)