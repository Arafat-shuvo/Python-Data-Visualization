from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, HoverTool

source = ColumnDataSource(data={
    "month": list(range(1, 7)),
    "sales": [12, 15, 14, 19, 23, 27],
    "label": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
})
p = figure(title="Monthly sales", x_axis_label="Month", y_axis_label="Sales",
           width=750, height=400, tools="pan,wheel_zoom,box_zoom,reset,save")
p.line("month", "sales", source=source, line_width=3, legend_label="Sales")
p.scatter("month", "sales", source=source, size=10)
p.add_tools(HoverTool(tooltips=[("Month", "@label"), ("Sales", "@sales")]))
p.legend.location = "top_left"
output_file("bokeh_chart.html")
show(p)
