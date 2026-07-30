import streamlit as st

from modules.loader import load_dataset
from modules.inspector import dataset_summary
from modules.validator import validate_dataset
from modules.dashboard import geometry_chart, datatype_chart

st.title("📊 GIS Dashboard")

uploaded_file = st.file_uploader(
    "Upload GIS Dataset",
    type=["geojson", "json", "zip"]
)

if uploaded_file:

    gdf = load_dataset(uploaded_file)

    summary = dataset_summary(gdf)

    st.subheader("Dataset Metrics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Features", summary["Number of Features"])
    c2.metric("Columns", summary["Number of Columns"])
    c3.metric("Geometry", summary["Geometry Type"])
    c4.metric("CRS", summary["Coordinate Reference System"])

    st.divider()

    st.subheader("Validation Results")

    st.dataframe(
        validate_dataset(gdf),
        use_container_width=True
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.plotly_chart(
            geometry_chart(gdf),
            use_container_width=True
        )

    with right:
        st.plotly_chart(
            datatype_chart(gdf),
            use_container_width=True
        )