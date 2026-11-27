import pandas as pd

data = {
    "Month": ["January", "February", "March", "April", "May", "June"],
    "Revenue": [80000, 85000, 82000, 95000, 110000, 130000],
    "Products_Sold": [400, 420, 410, 450, 500, 550],
}
df = pd.DataFrame(data)
df = df.set_index("Month")
print(df)

# ---------------- Part A ----------------

total_revenue = df["Revenue"].sum()
average_revenue = df["Revenue"].mean()
highest_month = df["Revenue"].idxmax()
lowest_month = df["Revenue"].idxmin()
total_products = df["Products_Sold"].sum()
df["Revenue_Per_Product"] = df["Revenue"] / df["Products_Sold"]
jan_to_jun_pct = (df.loc["June", "Revenue"] - df.loc["January", "Revenue"]) / df.loc["January", "Revenue"] * 100

print("Total revenue:", total_revenue)
print("Average monthly revenue:", average_revenue)
print("Highest revenue month:", highest_month)
print("Lowest revenue month:", lowest_month)
print("Total products sold:", total_products)
print("Revenue per product:")
print(df["Revenue_Per_Product"].round(2))
print("Revenue increase Jan to Jun (%):", round(jan_to_jun_pct, 2))

# ---------------- Part B ----------------

df["Revenue_Change"] = df["Revenue"].diff()
df["Revenue_Change_Pct"] = df["Revenue"].pct_change() * 100
print(df[["Revenue", "Revenue_Change", "Revenue_Change_Pct"]].round(2))

print("Revenue increased every month:", df["Revenue"].is_monotonic_increasing)
print("Months with a decline:", list(df[df["Revenue_Change"] < 0].index))
print("Feb to Mar change ($):", df.loc["March", "Revenue_Change"])
print("Feb to Mar change (%):", round(df.loc["March", "Revenue_Change_Pct"], 2))
print("Products sold increased Jan to Jun:", df.loc["June", "Products_Sold"] > df.loc["January", "Products_Sold"])
print("Revenue per product increased Jan to Jun:", df.loc["June", "Revenue_Per_Product"] > df.loc["January", "Revenue_Per_Product"])

# ---------------- Part C ----------------

# Key findings:
# 1. Revenue grew a lot over the six months, from $80,000 in January
#    to $130,000 in June (62.5% increase). Total revenue was $582,000.
# 2. Revenue dropped slightly in March ($3,000 less than February) but
#    after that it went up every month, with the biggest jump in June.
# 3. The company sold more products (400 to 550) and also earned more
#    per product ($200 to about $236).

# Is growth from more sales or higher revenue per product?
# Both. Products sold went up by 37.5% and revenue per product went up
# by about 18%. More sales volume was the bigger reason, but customers
# also spent more per item in the later months.

# Recommendations:
# 1. Look at what worked well in May and June (products, promotions etc.)
#    and keep doing more of it, like promoting higher priced products.
# 2. Find out why sales were low in March and plan promotions or
#    marketing for the slower months early in the year.
