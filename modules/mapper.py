import folium
from streamlit_folium import st_folium


def show_map(gdf):

    # Convert CRS to WGS84 if necessary
    if gdf.crs is not None:
        try:
            if gdf.crs.to_epsg() != 4326:
                gdf = gdf.to_crs(epsg=4326)
        except:
            pass

    # Create map
    m = folium.Map(
        location=[20, 0],
        zoom_start=2,
        tiles="CartoDB positron"
    )

    # Style polygons
    style_function = lambda feature: {
        "fillColor": "#4F81BD",
        "color": "#1F4E79",
        "weight": 1,
        "fillOpacity": 0.5,
    }

    # Tooltip (only if ADMIN exists)
    tooltip = None
    if "ADMIN" in gdf.columns:
        tooltip = folium.GeoJsonTooltip(
            fields=["ADMIN"],
            aliases=["Country:"]
        )

    folium.GeoJson(
        gdf,
        style_function=style_function,
        tooltip=tooltip,
        name="Countries"
    ).add_to(m)

    # Fit to dataset bounds
    minx, miny, maxx, maxy = gdf.total_bounds

    m.fit_bounds([
        [miny, minx],
        [maxy, maxx]
    ])

    folium.LayerControl().add_to(m)

    st_folium(
        m,
        width=None,
        height=700
    )