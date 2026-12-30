"""Creates a synthetic retail orders dataset with some deliberate data-quality problems."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
n = 5000
dates = pd.date_range("2024-01-01", "2025-12-31")
w = np.where(dates.month.isin([10, 11, 12]), 1.8, 1.0)
cats = {"Electronics": (8000, .12), "Clothing": (1500, .35), "Home": (3000, .25), "Beauty": (800, .40)}
cat = rng.choice(list(cats), n, p=[.25, .35, .22, .18])
disc = rng.choice([0, .05, .10, .20, .30], n, p=[.35, .2, .2, .15, .1])
qty = rng.integers(1, 5, n)
price = np.array([cats[c][0] for c in cat]) * rng.uniform(.6, 1.4, n)
sales = price * qty * (1 - disc)
profit = sales * (np.array([cats[c][1] for c in cat]) - disc * .9) / (1 - disc)
df = pd.DataFrame({
    "order_id": np.arange(1, n + 1),
    "order_date": rng.choice(dates, n, p=w / w.sum()),
    "customer_id": rng.zipf(1.3, n) % 900 + 1,
    "region": rng.choice(["North", "South", "East", "West"], n),
    "category": cat, "quantity": qty, "discount": disc,
    "sales": sales.round(2), "profit": profit.round(2)})
df.loc[rng.choice(n, 80, replace=False), "region"] = None
df.loc[rng.choice(n, 300, replace=False), "region"] = "north "
df = pd.concat([df, df.sample(60, random_state=1)])
df.to_csv("data/orders_raw.csv", index=False)
