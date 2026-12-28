import geopandas as gpd
import matplotlib.pyplot as plt

# GeoPandas includes a naturalearth_lowres sample in older releases only.
# For a portable first example, create point geometries from coordinates.
from shapely.geometry import Point
places = gpd.GeoDataFrame(
    {"city": ["Dhaka", "Chattogram", "Rajshahi"], "value": [100, 70, 45]},
    geometry=[Point(90.4125, 23.8103), Point(91.7973, 22.3569), Point(88.6042, 24.3745)],
    crs="EPSG:4326"
)
ax = places.plot(column="value", cmap="viridis", legend=True, markersize=90,
                 figsize=(7, 6), edgecolor="black")
for _, row in places.iterrows():
    ax.annotate(row["city"], (row.geometry.x, row.geometry.y), xytext=(5, 5),
                textcoords="offset points")
ax.set_title("Example city values (WGS84 coordinates)")
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
plt.tight_layout()
plt.show()
