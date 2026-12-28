import pandas as pd
import plotly.express as px

df = px.data.gapminder().query("year == 2007")
fig = px.scatter(
    df, x="gdpPercap", y="lifeExp", size="pop", color="continent",
    hover_name="country", log_x=True, size_max=55,
    title="GDP per capita vs life expectancy (2007)",
    labels={"gdpPercap": "GDP per capita (USD)", "lifeExp": "Life expectancy"}
)
fig.show()
fig.write_html("plotly_interactive_scatter.html")

# Interactive bar chart
bar = px.bar(df.nlargest(15, "pop"), x="country", y="pop", color="continent",
             title="Most populous countries")
bar.show()
