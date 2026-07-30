import plotly.express as px
import pandas as pd


def geometry_chart(gdf):
    geom_counts = (
        gdf.geometry.geom_type
        .value_counts()
        .reset_index()
    )

    geom_counts.columns = ["Geometry", "Count"]

    fig = px.pie(
        geom_counts,
        names="Geometry",
        values="Count",
        title="Geometry Distribution",
        hole=0.5
    )

    return fig


def datatype_chart(gdf):

    dtypes = pd.DataFrame({
        "Column": gdf.columns,
        "Datatype": gdf.dtypes.astype(str)
    })

    counts = (
        dtypes["Datatype"]
        .value_counts()
        .reset_index()
    )

    counts.columns = ["Datatype", "Count"]

    fig = px.bar(
        counts,
        x="Datatype",
        y="Count",
        title="Attribute Data Types"
    )

    return fig