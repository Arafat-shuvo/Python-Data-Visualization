import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Visualization Dashboard", layout="wide")
st.title("Python Data Visualization Dashboard")
df = pd.DataFrame({"Month": pd.date_range("2026-01-01", periods=6, freq="MS"),
                   "Sales": [120, 150, 135, 180, 210, 230],
                   "Region": ["North", "South", "North", "South", "North", "South"]})
regions = st.sidebar.multiselect("Region", df.Region.unique(), default=list(df.Region.unique()))
filtered = df[df.Region.isin(regions)]
a, b = st.columns(2)
a.metric("Total sales", f"{filtered.Sales.sum():,}")
b.metric("Average sales", f"{filtered.Sales.mean():.1f}")
st.dataframe(filtered, use_container_width=True)
st.plotly_chart(px.line(filtered, x="Month", y="Sales", color="Region", markers=True),
                use_container_width=True)
