# Visualization fundamentals

## 1. Start with the question
- Comparison: bar chart or dot plot.
- Trend over time: line chart.
- Relationship: scatter plot.
- Distribution: histogram, KDE, box or violin plot.
- Part-to-whole: stacked bar; pie charts only for a few categories.
- Geographic pattern: choropleth or point map.
- Missingness: missing-value matrix or heatmap.

## 2. Prepare tidy data
Each row should represent one observation; each column one variable; each cell one value. Parse dates, check types, handle missing values intentionally, and document units.

## 3. Core vocabulary
Figure = whole canvas; Axes = plotting area; Axis = x/y scale; Artist = visual element; legend = mapping from visual encodings to variables.

## 4. A minimal workflow
1. Load and inspect data.
2. Define the analytical question.
3. Choose a chart.
4. Map variables to position, color, size or shape.
5. Add title, units, legend and source.
6. Check readability and misleading encodings.
7. Export at suitable dimensions and resolution.

See [chart_selection_guide.md](chart_selection_guide.md).