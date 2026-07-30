import geopandas as gpd


def filter_kerala_districts(gdf):

    # Find the state column automatically
    possible_columns = ["NAME_1", "NAME_1_EN", "STATE", "state"]

    state_column = None

    for col in possible_columns:
        if col in gdf.columns:
            state_column = col
            break

    if state_column is None:
        raise ValueError("State name column not found.")

    kerala = gdf[gdf[state_column] == "Kerala"]

    return kerala