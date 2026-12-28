import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "month": pd.date_range("2026-01-01", periods=6, freq="MS"),
    "North": [12, 15, 14, 18, 20, 23],
    "South": [10, 11, 13, 15, 17, 19],
    "East": [8, 9, 11, 12, 14, 16],
})
df = df.set_index("month")

axes = df.plot(kind="line", marker="o", figsize=(9, 4), title="Monthly regional values")
axes.set_xlabel("Month")
axes.set_ylabel("Value")
axes.grid(alpha=0.25)
plt.tight_layout()
plt.show()

# Other quick plots:
df.plot(kind="bar", title="Grouped bar chart", figsize=(9, 4))
plt.tight_layout()
plt.show()
df.plot(kind="area", alpha=0.5, title="Area chart", figsize=(9, 4))
plt.tight_layout()
plt.show()
