
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from clean_and_eda import merged

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "visualizations"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Return Rate by Payment Method
return_rates = (
    merged.groupby("payment_method")["returned"]
    .mean()
    .mul(100)
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(return_rates.index, return_rates.values)

for bar, rate in zip(bars, return_rates.values):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{rate:.1f}%",
        ha="center",
        va="bottom"
    )

ax.set_title("COD Returns at 44.4% — 3x Card")
ax.set_xlabel("Payment Method")
ax.set_ylabel("Return Rate (%)")
ax.set_ylim(0, max(return_rates.values) * 1.2)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "return_rate_by_payment.png", dpi=300)
plt.close()

# Outlier-Corrected Monthly Revenue Trend
filtered_data = merged.loc[~merged["is_outlier"]].copy()
filtered_data["order_date"] = pd.to_datetime(filtered_data["order_date"])
filtered_data["year_month"] = filtered_data["order_date"].dt.to_period("M")

monthly_revenue = filtered_data.groupby("year_month")["order_value"].sum()
peak_month = monthly_revenue.idxmax().strftime("%B %Y")

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(monthly_revenue.index.astype(str), monthly_revenue.values, marker="o")

ax.set_title(f"Monthly Revenue Trend — Peak: {peak_month}")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (INR)")
ax.tick_params(axis="x", rotation=45)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_revenue_trend.png", dpi=300)
plt.close()
