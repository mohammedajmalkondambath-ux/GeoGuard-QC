import pandas as pd


def validate_dataset(gdf):
    """
    Performs basic GIS quality validation.
    """

    results = []

    # Missing Values
    missing = gdf.isnull().sum().sum()

    results.append({
        "Validation": "Missing Values",
        "Result": "Pass" if missing == 0 else "Fail",
        "Count": int(missing)
    })

    # Duplicate Records
    duplicates = gdf.duplicated().sum()

    results.append({
        "Validation": "Duplicate Records",
        "Result": "Pass" if duplicates == 0 else "Fail",
        "Count": int(duplicates)
    })

    # Missing CRS
    crs_missing = gdf.crs is None

    results.append({
        "Validation": "Coordinate Reference System",
        "Result": "Fail" if crs_missing else "Pass",
        "Count": 1 if crs_missing else 0
    })

    # Invalid Geometry
    invalid = (~gdf.geometry.is_valid).sum()

    results.append({
        "Validation": "Invalid Geometry",
        "Result": "Pass" if invalid == 0 else "Fail",
        "Count": int(invalid)
    })

    return pd.DataFrame(results)