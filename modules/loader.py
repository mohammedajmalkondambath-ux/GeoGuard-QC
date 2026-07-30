import geopandas as gpd
import tempfile
import zipfile
import os


def load_dataset(uploaded_file):
    """
    Load GeoJSON or zipped Shapefile into a GeoDataFrame.
    """

    filename = uploaded_file.name.lower()

    if filename.endswith(".geojson") or filename.endswith(".json"):

        with tempfile.NamedTemporaryFile(delete=False, suffix=".geojson") as tmp:
            tmp.write(uploaded_file.read())
            path = tmp.name

        gdf = gpd.read_file(path)
        return gdf

    elif filename.endswith(".zip"):

        temp_dir = tempfile.mkdtemp()

        zip_path = os.path.join(temp_dir, uploaded_file.name)

        with open(zip_path, "wb") as f:
            f.write(uploaded_file.read())

        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(temp_dir)

        shp = None

        for file in os.listdir(temp_dir):
            if file.endswith(".shp"):
                shp = os.path.join(temp_dir, file)

        if shp is None:
            raise Exception("No Shapefile found inside ZIP.")

        gdf = gpd.read_file(shp)

        return gdf

    else:

        raise Exception("Unsupported File Type")