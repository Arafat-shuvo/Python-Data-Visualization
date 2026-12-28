import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="whitegrid", context="notebook")
tips = sns.load_dataset("tips")  # example dataset bundled with Seaborn

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time", size="size", ax=axes[0])
axes[0].set_title("Bill vs tip")
sns.boxplot(data=tips, x="day", y="total_bill", hue="sex", ax=axes[1])
axes[1].set_title("Bill distribution by day")
fig.tight_layout()
plt.show()

# Correlation heatmap for numeric columns
numeric = tips.select_dtypes(include="number")
sns.heatmap(numeric.corr(), annot=True, cmap="vlag", center=0)
plt.title("Correlation matrix")
plt.tight_layout()
plt.show()
