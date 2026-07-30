import streamlit as st

st.set_page_config(
    page_title="GeoGuard QC",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Custom CSS
# -----------------------------

st.markdown("""
<style>

.main{
    background-color:#f5f7fb;
}

.block-container{
    padding-top:2rem;
}

.title{
    font-size:42px;
    font-weight:700;
    color:#0F4C81;
}

.subtitle{
    font-size:18px;
    color:#666666;
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 3px 15px rgba(0,0,0,0.08);
}

hr{
    margin-top:30px;
    margin-bottom:30px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/684/684908.png",
        width=80
    )

    st.title("GeoGuard QC")

    st.success("AI Powered GIS Quality Control")

    st.markdown("---")

    st.markdown("### Navigation")

    st.write("🏠 Home")
    st.write("📂 Dataset Upload")
    st.write("📊 Dashboard")
    st.write("🛡 Validation")
    st.write("🗺 Interactive Map")
    st.write("📄 Reports")

    st.markdown("---")

    st.info("Version 1.0")

# -----------------------------
# Header
# -----------------------------

st.markdown(
    "<div class='title'>🌍 GeoGuard QC</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>AI Powered GIS Data Validation & Quality Assurance Platform</div>",
    unsafe_allow_html=True
)

st.write("")

# -----------------------------
# KPI Cards
# -----------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric("Supported Formats", "GeoJSON / SHP")
c2.metric("Validation Rules", "4")
c3.metric("GIS Libraries", "GeoPandas")
c4.metric("Status", "Ready")

st.divider()

# -----------------------------
# About
# -----------------------------

left, right = st.columns([2,1])

with left:

    st.markdown("## 🚀 About GeoGuard QC")

    st.write("""
GeoGuard QC is an AI-powered GIS Quality Assurance platform designed to help
GIS Analysts inspect, validate and assess spatial datasets.

Current Features

- Upload GeoJSON & Shapefiles
- Dataset Inspection
- Attribute Summary
- CRS Detection
- Geometry Validation
- Interactive Mapping
- Quality Validation
""")

with right:

    st.info("""
### Upcoming

✅ Quality Score

✅ PDF Reports

✅ AI Anomaly Detection

✅ Duplicate Geometry Detection

✅ Advanced GIS Validation
""")

st.divider()

st.success("✔ GeoGuard QC is ready. Use the left sidebar to navigate through the application.")