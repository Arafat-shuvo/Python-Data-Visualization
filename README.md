# Python Data Visualization — Complete Learning Repository

A structured, hands-on guide to learning Python data visualization libraries, from beginner fundamentals to advanced and interactive dashboards. Each library has its own folder with explanations, runnable examples, chart types, customization, and practical exercises.

> **Note:** This repository is a learning curriculum. Examples use generated/sample data so they run without private datasets. Add your own datasets inside `data/`.

## Learning roadmap

1. Python visualization foundations: NumPy, Pandas, tidy data, chart selection, color, labels, scales and accessibility.
2. Static charts: Matplotlib, Seaborn, Pandas plotting and Plotnine.
3. Interactive charts: Plotly, Altair and Bokeh.
4. Maps and geospatial visualization: GeoPandas and Folium.
5. Specialized visualization: Missingno, WordCloud, NetworkX and Squarify.
6. Dashboards and apps: Streamlit and Dash.
7. Comparison, performance, export, reproducibility and a capstone project.

## Repository structure

```text
Python-Data-Visualization/
├── README.md
├── requirements.txt
├── data/
│   └── README.md
├── 00_fundamentals/
│   ├── README.md
│   └── chart_selection_guide.md
├── 01_matplotlib/
│   ├── README.md
│   └── examples.py
├── 02_seaborn/
│   ├── README.md
│   └── examples.py
├── 03_pandas_visualization/
│   ├── README.md
│   └── examples.py
├── 04_plotly/
│   ├── README.md
│   └── examples.py
├── 05_altair/
│   ├── README.md
│   └── examples.py
├── 06_bokeh/
│   ├── README.md
│   └── examples.py
├── 07_plotnine/
│   ├── README.md
│   └── examples.py
├── 08_geopandas/
│   ├── README.md
│   └── examples.py
├── 09_folium/
│   ├── README.md
│   └── examples.py
├── 10_missingno/
│   ├── README.md
│   └── examples.py
├── 11_wordcloud/
│   ├── README.md
│   └── examples.py
├── 12_networkx/
│   ├── README.md
│   └── examples.py
├── 13_squarify/
│   ├── README.md
│   └── examples.py
├── 14_streamlit/
│   ├── README.md
│   └── app.py
└── 15_dash/
    ├── README.md
    └── app.py
```

## Libraries covered

| Library | Main purpose | Typical output |
|---|---|---|
| Matplotlib | Foundational, highly customizable plotting | Static figures |
| Seaborn | Statistical visualization with attractive defaults | Static figures |
| Pandas plotting | Quick plots directly from Series/DataFrames | Static figures |
| Plotly | Interactive, publication-quality charts | HTML / interactive |
| Altair | Declarative statistical visualization | Interactive / HTML |
| Bokeh | Browser-based interactive visualization | HTML / web |
| Plotnine | Grammar of Graphics (ggplot-style) | Static figures |
| GeoPandas | Plotting and analyzing spatial vector data | Maps |
| Folium | Interactive Leaflet maps in Python | HTML maps |
| Missingno | Visualizing missing-data patterns | Static figures |
| WordCloud | Word-frequency visualization | Image |
| NetworkX | Graphs and network structures | Static / interactive with extensions |
| Squarify | Treemaps | Static figures |
| Streamlit | Data apps and dashboard interfaces | Web app |
| Dash | Analytical web dashboards | Web app |

## Setup

Python 3.10+ is recommended. Create and activate a virtual environment:

```bash
git clone https://github.com/Arafat-shuvo/Tableau-.git
cd Tableau-
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Some libraries have optional system or geospatial dependencies. Install only the library you need if a full installation is inconvenient:

```bash
pip install matplotlib seaborn pandas plotly
```

Run an example from the repository root:

```bash
python 01_matplotlib/examples.py
python 02_seaborn/examples.py
python 04_plotly/examples.py
```

Run the dashboard examples:

```bash
streamlit run 14_streamlit/app.py
python 15_dash/app.py
```

## Recommended learning sequence

- **Beginner:** fundamentals → Matplotlib → Pandas plotting → Seaborn.
- **Intermediate:** Plotly → Altair → Bokeh → Plotnine.
- **Geospatial:** GeoPandas → Folium.
- **Specialized:** Missingno → WordCloud → NetworkX → Squarify.
- **Portfolio:** Streamlit / Dash → capstone dashboard.

## What each library folder should teach

Each folder includes a short guide and executable Python examples. The examples are organized around:
- Installation and imports
- First plot and data preparation
- Line, bar, scatter, histogram and distribution charts where supported
- Categorical, statistical, matrix and composition charts where supported
- Titles, labels, legends, themes, colors and annotations
- Subplots / facets / interactive controls where supported
- Saving and exporting results
- Common mistakes, best practices and practice tasks

## Visualization best practices

1. Match the chart to the question; do not use a chart only because it looks attractive.
2. Label axes, units, categories and time ranges clearly.
3. Use color consistently and consider color-vision accessibility.
4. Avoid misleading axis limits and unnecessary 3D effects.
5. Show uncertainty and sample size when they matter.
6. Keep data preparation separate from plotting code.
7. Save reproducible scripts, package versions and data sources.
8. Use static charts for precise reports and interactive charts when exploration adds value.

## Learning resources

- [Matplotlib documentation](https://matplotlib.org/stable/)
- [Seaborn documentation](https://seaborn.pydata.org/)
- [Pandas visualization guide](https://pandas.pydata.org/docs/user_guide/visualization.html)
- [Plotly Python documentation](https://plotly.com/python/)
- [Altair documentation](https://altair-viz.github.io/)
- [Bokeh documentation](https://docs.bokeh.org/)
- [GeoPandas documentation](https://geopandas.org/)
- [Folium documentation](https://python-visualization.github.io/folium/)
- [Streamlit documentation](https://docs.streamlit.io/)
- [Dash documentation](https://dash.plotly.com/)

## Contribution and progress

Use each folder as a mini-course. Add new examples with clear variable names, comments, reproducible data and expected output descriptions. Do not commit large private datasets or generated environment folders.

**Author:** [Arafat-shuvo](https://github.com/Arafat-shuvo)

---

## 💖 Support My Work

If you find this project helpful, consider supporting my work on Patreon.

[![Support me on Patreon](https://img.shields.io/badge/Support%20me%20on-Patreon-FF424D?style=for-the-badge&logo=patreon&logoColor=white)](https://www.patreon.com/ArafatShuvo)
