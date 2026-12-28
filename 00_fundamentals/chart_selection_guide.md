# Chart selection guide

| Question | Recommended chart | Common caution |
|---|---|---|
| How does a metric change over time? | Line | Sort time values; avoid too many lines |
| Which categories are largest? | Sorted bar / dot | Start bars at zero |
| Are two numeric variables related? | Scatter | Check overplotting |
| What is the distribution? | Histogram / KDE | State bin width; KDE can hide discreteness |
| How do groups differ? | Box / violin / strip | Show sample size where useful |
| How do values correlate? | Heatmap | Correlation is not causation |
| What is the composition? | Stacked bar / treemap | Avoid too many segments |
| Where are events concentrated? | Point map / density map | Use an appropriate projection |
| Where are values high or low by region? | Choropleth | Normalize by population/area when needed |

## Design checklist
- Is the chart answering one clear question?
- Are axes, units, date ranges and categories explicit?
- Is the color palette accessible?
- Are labels and legends readable?
- Are uncertainty, sample size and data source disclosed?
- Does the chart remain understandable in grayscale or print?