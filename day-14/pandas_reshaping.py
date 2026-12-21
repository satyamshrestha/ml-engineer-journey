import pandas as pd

data = {
    "Product": ["Laptop", "Laptop", "Mouse", "Mouse"],
    "Month": ["Jan", "Feb", "Jan", "Feb"],
    "Sales": [100, 150, 50, 75]
}

df = pd.DataFrame(data)

print(df)
wide = df.pivot(columns="Month", index="Product", values="Sales")
print(wide)
retain = wide.reset_index().melt(id_vars="Product", var_name="Month", value_name="Sales")
print(retain)

data = {
    "Product": ["Laptop", "Laptop", "Mouse", "Mouse"],
    "Month": ["Jan", "Jan", "Jan", "Feb"],
    "Sales": [100, 150, 50, 75]
}

df = pd.DataFrame(data)

agg_wide = df.pivot_table(columns="Month", index="Product", values="Sales", aggfunc="sum")
print(agg_wide)