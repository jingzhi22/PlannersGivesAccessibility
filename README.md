# Planners' Basemap Visualizer

A lightweight web viewer for Singapore urban-planning geospatial data. It overlays GeoJSON datasets from URA, LTA, NParks, and SportSG (via data.gov.sg) on top of the [OneMap](https://www.onemap.gov.sg/) basemap using Leaflet.

## Features

- OneMap basemap with switchable styles (Default / Grey / Night / Original) and adjustable opacity
- Toggleable layers grouped by agency:
  - **URA** — Master Plan 2019 Land Use (by region)
  - **LTA** — Cycling paths, School/Silver Zones, Traffic signals, Bridges/Flyovers, MP2025 Rail Stations
  - **NParks** — Parks & Nature Reserves, Parks, Park Facilities
  - **SportSG** — DUS Sport Facilities
- Auto-generated land-use legend based on URA Master Plan 2019 palette
- Click any feature for a popup of its attributes
- Dark mode (follows system preference)

## Data

GeoJSON files live under `raw_data/` (organised into `URA/`, `LTA/`, `NPARKS/`, `SPORTSG/` subfolders). The layer registry in `index.html` references paths like `raw_data/<file>.geojson` — adjust the paths to match your folder layout if needed.

## Running locally

The app is a single static `index.html`, but it uses `fetch()` to load GeoJSON files, so it must be served over HTTP (opening the file directly with `file://` will fail CORS).

Pick any one of these from the project root:

```powershell
# Python 3
python -m http.server 8000

# Node (no install)
npx serve .

# PHP
php -S localhost:8000
```

Then open <http://localhost:8000> in your browser.

## Deploying

Any static host works. On GitHub Pages, push the repo and enable Pages — `index.html` and `raw_data/` are all that is needed.
