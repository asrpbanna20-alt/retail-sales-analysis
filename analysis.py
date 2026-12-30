"""Clean the data, run the SQL queries in SQLite, save results and charts."""
import os, re, sqlite3
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, pandas as pd

os.makedirs("charts", exist_ok=True)
df = pd.read_csv("data/orders_raw.csv")
raw = len(df)
df = df.drop_duplicates()
df["region"] = df["region"].str.strip().str.title().fillna("Unknown")
df.to_csv("data/orders_clean.csv", index=False)
print(f"Rows: {raw} raw, {len(df)} clean")

con = sqlite3.connect(":memory:")
df.to_sql("orders", con, index=False)
res = {}
for block in open("sql/queries.sql").read().split("-- name: ")[1:]:
    name, q = block.split("\n", 1)
    res[name] = pd.read_sql(q, con)
    print(f"\n{name}\n{res[name].to_string(index=False)}")

def chart(name, x, y, title, kind="bar"):
    d = res[name]
    ax = d.plot(x=x, y=y, kind=kind, figsize=(9, 4.5), title=title, legend=isinstance(y, list))
    ax.set_xlabel("")
    plt.tight_layout(); plt.savefig(f"charts/{name}.png", dpi=150); plt.close()

chart("category_performance", "category", ["sales", "profit"], "Sales and profit by category (INR)")
chart("discount_impact", "discount", "margin_pct", "Profit margin (%) by discount level")
chart("monthly_sales", "month", "sales", "Monthly sales (INR)", "line")
