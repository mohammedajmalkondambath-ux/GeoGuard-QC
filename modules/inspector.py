import pandas as pd


def dataset_summary(gdf):
    """
    Returns a summary of the uploaded GIS dataset.
    """

    summary = {
        "Number of Features": len(gdf),
        "Number of Columns": len(gdf.columns),
        "Geometry Type": ", ".join(gdf.geometry.geom_type.unique()),
        "Coordinate Reference System": str(gdf.crs),
        "Missing Values": int(gdf.isnull().sum().sum()),
        "Duplicate Records": int(gdf.duplicated().sum()),
        "Valid Geometries": int(gdf.geometry.is_valid.sum()),
        "Invalid Geometries": int((~gdf.geometry.is_valid).sum())
    }

    return summary


def attribute_summary(gdf):
    """
    Returns information about every attribute.
    """

    attributes = []

    for column in gdf.columns:

        attributes.append({

            "Column Name": column,

            "Data Type": str(gdf[column].dtype),

            "Missing Values": int(gdf[column].isnull().sum()),

            "Unique Values": int(gdf[column].nunique())

        })

    return pd.DataFrame(attributes)