import folium
from folium.plugins import MiniMap

m = folium.Map(location=[23.8, 90.4], zoom_start=7, tiles="CartoDB positron")
for name, lat, lon in [("Dhaka",23.8103,90.4125),("Chattogram",22.3569,91.7973),("Rajshahi",24.3745,88.6042)]:
    folium.Marker([lat,lon], popup=name, tooltip=name).add_to(m)
MiniMap().add_to(m)
m.save("folium_map.html")
print("Saved folium_map.html")
