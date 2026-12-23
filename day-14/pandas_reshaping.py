import pandas as pd

data = {
    "Product": ["Laptop", "Laptop", "Laptop", "Mouse", "Mouse", "Keyboard", "Keyboard"],
    "Month": ["Jan", "Jan", "Feb", "Jan", "Feb", "Jan", "Feb"],
    "Region": ["Seoul", "Busan", "Seoul", "Seoul", "Busan", "Busan", "Seoul"],
    "Sales": [100, 50, 150, 50, 75, 80, 120]
}

df = pd.DataFrame(data)

# Task 1
try:
    pivoted = df.pivot(index="Product", columns="Month", values="Sales")
    print(pivoted)
except ValueError as e:
    print("pivot() cannot handle duplicate Product-Month combinations.", e)


# Task 2
wide = df.pivot_table(index="Product", columns="Month", values="Sales", aggfunc="sum")


# Task 3
retain = wide.reset_index().melt(id_vars="Product", var_name="Month", value_name="Sales")


# Task 4
stacked = wide.stack()


# Task 5
unstacked = stacked.unstack()


# Task 6
print(df)
print(wide)
print(retain)
print(stacked)
print(unstacked)


# pivot() cannot handle duplicate Product-Month combinations, because each combination must map to exactly one Sales value.