import geopandas as gpd
from pathlib import Path

SRC = Path(__file__).parent / "temp" / "_extracted"
DST = Path(__file__).parent / "raw_data" / "LTA"
DST.mkdir(parents=True, exist_ok=True)

jobs = [
    ("Footpath_Sep2026/Footpath.shp", "Footpath.geojson"),
    ("PedestrainOverheadbridge_UnderPass_Sep2026/PedestrainOverheadbridge.shp", "PedestrianOverheadbridge_Underpass.geojson"),
    ("Railing_Sep2026/Railing.shp", "Railing.geojson"),
    ("RoadCrossing_Sep2026/RoadCrossing.shp", "RoadCrossing.geojson"),
    ("RoadSectionLine_Sep2026/RoadSectionLine.shp", "RoadSectionLine.geojson"),
]

for src_rel, out_name in jobs:
    src = SRC / src_rel
    gdf = gpd.read_file(src)
    print(f"{src.name}: {len(gdf)} features, crs={gdf.crs}")
    if gdf.crs is None:
        print(f"  !! no CRS, skipping")
        continue
    gdf = gdf.to_crs(epsg=4326)
    out = DST / out_name
    gdf.to_file(out, driver="GeoJSON")
    size_mb = out.stat().st_size / (1024 * 1024)
    print(f"  -> {out} ({size_mb:.1f} MB)")
