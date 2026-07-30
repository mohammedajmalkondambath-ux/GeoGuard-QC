import streamlit as st

from modules.loader import load_dataset
from modules.inspector import dataset_summary, attribute_summary
from modules.mapper import show_map
from modules.validator import validate_dataset


st.title("📂 Dataset Upload & Inspection")

uploaded_file = st.file_uploader(
    "Upload GeoJSON or ZIP Shapefile",
    type=["geojson", "json", "zip"]
)


if uploaded_file:

    try:

        # Load Dataset
        gdf = load_dataset(uploaded_file)

        st.success("✅ Dataset Loaded Successfully")

        # ============================
        # DATASET OVERVIEW
        # ============================

        summary = dataset_summary(gdf)

        st.subheader("📊 Dataset Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Features",
            summary["Number of Features"]
        )

        col2.metric(
            "Columns",
            summary["Number of Columns"]
        )

        col3.metric(
            "Geometry",
            summary["Geometry Type"]
        )

        col4.metric(
            "CRS",
            summary["Coordinate Reference System"]
        )

        st.markdown("---")

        # ============================
        # DATA QUALITY
        # ============================

        st.subheader("✅ Data Quality")

        q1, q2, q3, q4 = st.columns(4)

        q1.metric(
            "Missing Values",
            summary["Missing Values"]
        )

        q2.metric(
            "Duplicate Records",
            summary["Duplicate Records"]
        )

        q3.metric(
            "Valid Geometry",
            summary["Valid Geometries"]
        )

        q4.metric(
            "Invalid Geometry",
            summary["Invalid Geometries"]
        )

        st.markdown("---")

        # ============================
        # VALIDATION RESULTS
        # ============================

        st.subheader("🛡 Validation Results")

        validation_df = validate_dataset(gdf)

        st.dataframe(
            validation_df,
            use_container_width=True
        )

        st.markdown("---")

        # ============================
        # ATTRIBUTE INFORMATION
        # ============================

        st.subheader("📋 Attribute Information")

        st.dataframe(
            attribute_summary(gdf),
            use_container_width=True
        )

        st.markdown("---")

        # ============================
        # DATASET PREVIEW
        # ============================

        st.subheader("🗂 Dataset Preview")

        st.dataframe(
            gdf,
            use_container_width=True
        )

        st.markdown("---")

        # ============================
        # INTERACTIVE MAP
        # ============================

        st.subheader("🗺 Interactive Map")

        show_map(gdf)

    except Exception as e:

        st.error(f"❌ Error: {e}")