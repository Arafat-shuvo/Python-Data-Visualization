import numpy as np
import matplotlib.pyplot as plt

# Synthetic monthly data
months = np.arange(1, 13)
sales = np.array([12, 15, 14, 18, 21, 19, 24, 26, 23, 29, 31, 35])

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes[0, 0].plot(months, sales, marker="o", label="Sales")
axes[0, 0].set(title="Monthly sales trend", xlabel="Month", ylabel="Sales (units)")
axes[0, 0].grid(alpha=0.25)
axes[0, 0].legend()

categories = ["A", "B", "C", "D"]
values = [25, 40, 30, 55]
axes[0, 1].bar(categories, values)
axes[0, 1].set(title="Sales by category", ylabel="Sales")

rng = np.random.default_rng(42)
x = rng.normal(0, 1, 150)
y = 0.7 * x + rng.normal(0, 0.6, 150)
axes[1, 0].scatter(x, y, alpha=0.65)
axes[1, 0].set(title="Relationship", xlabel="X", ylabel="Y")

axes[1, 1].hist(rng.normal(50, 10, 500), bins=20, edgecolor="white")
axes[1, 1].set(title="Distribution", xlabel="Value", ylabel="Frequency")

fig.suptitle("Matplotlib: four chart fundamentals")
fig.tight_layout()
fig.savefig("matplotlib_fundamentals.png", dpi=200, bbox_inches="tight")
plt.show()
