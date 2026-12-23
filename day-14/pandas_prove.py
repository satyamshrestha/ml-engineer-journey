import pandas as pd

data = {
    "Department": ["Electronics", "Electronics", "Electronics",
                   "Furniture", "Furniture", "Furniture",
                   "Clothing", "Clothing", "Clothing"],
    "Month": ["Jan", "Jan", "Feb",
              "Jan", "Feb", "Feb",
              "Jan", "Feb", "Feb"],
    "Region": ["Seoul", "Busan", "Seoul",
               "Seoul", "Busan", "Seoul",
               "Busan", "Seoul", "Busan"],
    "Revenue": [1200, 800, 1500, 900, 1100, 700, 600, 950, 400]
}

df = pd.DataFrame(data)

revenue_sum = df.pivot_table(index="Department", columns="Month", values="Revenue", aggfunc="sum")
print(revenue_sum)


revenue_avg = df.pivot_table(index="Department", columns="Month", values="Revenue", aggfunc="mean")
print(revenue_avg)


retain = revenue_sum.reset_index().melt(id_vars="Department", var_name="Month", value_name="Revenue")
print(retain)


stacked = revenue_sum.stack()
print(stacked)


original = stacked.unstack()
print(original)
print("Revenue per Department:\n", original.sum(axis=1))