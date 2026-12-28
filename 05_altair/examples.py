import altair as alt
import pandas as pd

source = pd.DataFrame({
    "month": pd.date_range("2026-01-01", periods=12, freq="MS"),
    "revenue": [12, 14, 13, 17, 19, 18, 22, 25, 24, 28, 30, 34],
    "region": ["North", "South"] * 6
})
chart = alt.Chart(source).mark_line(point=True).encode(
    x=alt.X("month:T", title="Month"),
    y=alt.Y("revenue:Q", title="Revenue"),
    color=alt.Color("region:N", title="Region"),
    tooltip=["month:T", "region:N", "revenue:Q"]
).properties(title="Monthly revenue by region", width=650, height=350).interactive()
chart.show()
chart.save("altair_chart.html")
