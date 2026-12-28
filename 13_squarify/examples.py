import matplotlib.pyplot as plt
import squarify

labels = ["Electronics", "Food", "Clothing", "Books", "Sports"]
sizes = [42, 25, 18, 9, 6]
fig, ax = plt.subplots(figsize=(10, 6))
squarify.plot(sizes=sizes, label=labels, pad=True, alpha=0.8, ax=ax)
ax.set_title("Category share treemap")
ax.axis("off")
plt.tight_layout()
plt.show()
