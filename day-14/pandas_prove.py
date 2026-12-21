import pandas as pd

data = {
    "Product": ["Laptop", "Laptop", "Laptop", "Mouse", "Mouse"],
    "Month": ["Jan", "Jan", "Feb", "Jan", "Feb"],
    "Sales": [100, 50, 150, 50, 75]
}

df = pd.DataFrame(data)

print(df)
agg_table = df.pivot_table(columns="Month", index="Product", values="Sales", aggfunc="sum")
print(agg_table)

print(agg_table.sum(axis=1))

df = df.melt(
    id_vars=["Product", "Month"],
    value_vars=["Sales"]
)
print(df)

'''
Because each index-column combination must identify exactly one value in pivot(). pivot_table() resolves this by applying an aggregation function.
'''