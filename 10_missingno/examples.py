import pandas as pd
import numpy as np
import missingno as msno
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
df = pd.DataFrame({"age":rng.integers(18,70,100),
                   "income":rng.normal(45000,12000,100),
                   "score":rng.normal(70,10,100)})
df.loc[rng.choice(df.index,20,replace=False),"income"] = np.nan
df.loc[rng.choice(df.index,12,replace=False),"score"] = np.nan
msno.matrix(df); plt.show()
msno.heatmap(df); plt.show()
msno.bar(df); plt.show()
