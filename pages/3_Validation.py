import streamlit as st

from modules.loader import load_dataset
from modules.qc_engine import GISQualityEngine

st.title("🛡 GIS Validation Center")

uploaded = st.file_uploader(
    "Upload GIS Dataset",
    type=["geojson", "json", "zip"]
)

if uploaded:

    gdf = load_dataset(uploaded)

    engine = GISQualityEngine(gdf)

    report = engine.run()

    st.dataframe(
        report,
        use_container_width=True
    )