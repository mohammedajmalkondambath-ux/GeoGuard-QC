import os
import geopandas as gpd

from modules.filter import filter_kerala_districts

# Read India district dataset
gdf = gpd.read_file("data/india/gadm41_IND_2.shp")

print("Original Dataset Shape:", gdf.shape)

# Filter Kerala districts
kerala = filter_kerala_districts(gdf)

print("Kerala Dataset Shape:", kerala.shape)

# Show district names
print("\nDistricts Found:")

# Automatically find the district name column
district_col = None
for col in ["NAME_2", "NAME_2_EN", "DISTRICT", "district"]:
    if col in kerala.columns:
        district_col = col
        break

if district_col:
    print(kerala[district_col].tolist())
else:
    print("District name column not found.")

# Create output folder if needed
os.makedirs("data/kerala", exist_ok=True)

# Save as GeoJSON
output_file = "data/kerala/kerala_districts.geojson"

kerala.to_file(output_file, driver="GeoJSON")

print("\n✅ Kerala dataset saved successfully!")
print(f"Location: {output_file}")