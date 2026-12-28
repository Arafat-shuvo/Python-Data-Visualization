import pandas as pd
from plotnine import ggplot, aes, geom_point, geom_smooth, labs, theme_minimal

df = pd.DataFrame({
    "hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "score": [48, 52, 57, 61, 66, 70, 73, 82],
    "group": ["A", "A", "B", "B", "A", "B", "A", "B"]
})
plot = (
    ggplot(df, aes(x="hours", y="score", color="group"))
    + geom_point(size=3)
    + geom_smooth(method="lm", se=True)
    + labs(title="Study hours and score", x="Study hours", y="Score")
    + theme_minimal()
)
print(plot)
