import pandas as pd


class GISQualityEngine:

    def __init__(self, gdf):
        self.gdf = gdf
        self.results = []

    def add_result(self, check, status, count, severity, recommendation):

        self.results.append({
            "Validation": check,
            "Status": status,
            "Issues": count,
            "Severity": severity,
            "Recommendation": recommendation
        })

    # ----------------------------------------------------

    def check_missing_values(self):

        missing = int(self.gdf.isnull().sum().sum())

        self.add_result(
            "Missing Values",
            "PASS" if missing == 0 else "FAIL",
            missing,
            "High" if missing else "None",
            "Fill missing attribute values."
        )

    # ----------------------------------------------------

    def check_duplicate_records(self):

        duplicates = int(self.gdf.duplicated().sum())

        self.add_result(
            "Duplicate Records",
            "PASS" if duplicates == 0 else "FAIL",
            duplicates,
            "Medium" if duplicates else "None",
            "Remove duplicate records."
        )

    # ----------------------------------------------------

    def check_invalid_geometry(self):

        invalid = int((~self.gdf.geometry.is_valid).sum())

        self.add_result(
            "Invalid Geometry",
            "PASS" if invalid == 0 else "FAIL",
            invalid,
            "Critical" if invalid else "None",
            "Repair invalid geometries."
        )

    # ----------------------------------------------------

    def check_empty_geometry(self):

        empty = int(self.gdf.geometry.is_empty.sum())

        self.add_result(
            "Empty Geometry",
            "PASS" if empty == 0 else "FAIL",
            empty,
            "Critical" if empty else "None",
            "Delete or repair empty geometry."
        )

    # ----------------------------------------------------

    def check_crs(self):

        missing = self.gdf.crs is None

        self.add_result(
            "Coordinate Reference System",
            "PASS" if not missing else "FAIL",
            0 if not missing else 1,
            "High" if missing else "None",
            "Assign EPSG:4326 or appropriate CRS."
        )

    # ----------------------------------------------------

    def run(self):

        self.check_missing_values()
        self.check_duplicate_records()
        self.check_invalid_geometry()
        self.check_empty_geometry()
        self.check_crs()

        return pd.DataFrame(self.results)