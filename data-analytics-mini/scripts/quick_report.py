"""Szybki raport z sales_2024.csv — bez notebooka."""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_2024.csv"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
print("raw:", df.shape)
print(df.dtypes)
print()

# --- cleaning (minimum żeby dało się agregować) ---
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["city"] = df["city"].astype(str).str.strip().str.title()
df["channel"] = df["channel"].astype(str).str.strip().str.lower()
df["discount"] = pd.to_numeric(df["discount"], errors="coerce").fillna(0)
df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")
df["qty"] = pd.to_numeric(df["qty"], errors="coerce")

# wyrzucam wiersze bez daty / revenue
before = len(df)
df = df.dropna(subset=["date", "revenue"])
print(f"dropnięte puste: {before - len(df)}")

df["month"] = df["date"].dt.to_period("M").astype(str)
df["is_return"] = df["revenue"] < 0

print("\n--- overview ---")
print("przychód netto:", round(df["revenue"].sum(), 2))
print("zamówienia:", df["order_id"].nunique())
print("zwroty (wiersze):", int(df["is_return"].sum()))
print()

# top miasta
by_city = (
    df.groupby("city", as_index=False)["revenue"]
    .sum()
    .sort_values("revenue", ascending=False)
)
print("miasta:")
print(by_city.to_string(index=False))
print()

by_cat = (
    df.groupby("category", as_index=False)["revenue"]
    .sum()
    .sort_values("revenue", ascending=False)
)
print("kategorie:")
print(by_cat.to_string(index=False))

sns.set_theme(style="whitegrid", context="notebook")

# 1) przychód po miesiącach
monthly = df.groupby("month", as_index=False)["revenue"].sum()
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(monthly["month"], monthly["revenue"], marker="o")
ax.set_title("Przychód netto po miesiącach")
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig(OUT / "revenue_by_month.png", dpi=140)
plt.close(fig)

# 2) miasta
fig, ax = plt.subplots(figsize=(8, 4))
sns.barplot(data=by_city, x="city", y="revenue", ax=ax, color="#4C78A8")
ax.set_title("Przychód wg miasta")
ax.tick_params(axis="x", rotation=30)
fig.tight_layout()
fig.savefig(OUT / "revenue_by_city.png", dpi=140)
plt.close(fig)

# 3) kanał x kategoria
pivot = df.pivot_table(
    index="category", columns="channel", values="revenue", aggfunc="sum", fill_value=0
)
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="Blues", ax=ax)
ax.set_title("Przychód: kategoria x kanał")
fig.tight_layout()
fig.savefig(OUT / "heatmap_category_channel.png", dpi=140)
plt.close(fig)

# dump do excela na wszelki wypadek
summary = df.groupby(["month", "city", "category", "channel"], as_index=False).agg(
    revenue=("revenue", "sum"),
    qty=("qty", "sum"),
    orders=("order_id", "nunique"),
)
summary.to_excel(OUT / "summary.xlsx", index=False)

print("\nzapisane do", OUT)
for p in sorted(OUT.glob("*")):
    print(" -", p.name)
