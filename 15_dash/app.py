from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

app = Dash(__name__)
df = pd.DataFrame({"month": pd.date_range("2026-01-01", periods=6, freq="MS"),
                   "sales": [120, 150, 135, 180, 210, 230],
                   "region": ["North", "South", "North", "South", "North", "South"]})
app.layout = html.Div([html.H1("Sales dashboard"),
    dcc.Dropdown(options=[{"label": r, "value": r} for r in df.region.unique()],
                 value="North", id="region"), dcc.Graph(id="chart")])
@app.callback(Output("chart", "figure"), Input("region", "value"))
def update_chart(region):
    return px.line(df[df.region == region], x="month", y="sales", markers=True,
                   title=f"Sales trend — {region}")
if __name__ == "__main__":
    app.run(debug=True)
