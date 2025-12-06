import pandas as pd
import folium
from folium.plugins import MarkerCluster

df = pd.read_excel("Dataset.xlsx")
print(df.columns)


#base map centered at average location
base_map = folium.Map(location=[df['Latitude'].mean(), df['Longitude'].mean()], zoom_start=6)

marker_cluster = MarkerCluster().add_to(base_map)

#restaurant on the map
for index, row in df.iterrows():
    folium.Marker(
        location=[row['Latitude'], row['Longitude']],
        popup=row['Restaurant Name']
    ).add_to(marker_cluster)

base_map.save("restaurant_map.html")

print("Map created successfully! Open 'restaurant_map.html' to view it.")
