# Flood Intelligence

A software-only urban flood nowcasting prototype for Chennai's T. Nagar pilot ward.

The project provides a street-level flood-risk interface with:

- illustrative flood-risk map markers
- modeled rainfall and drainage data
- safer-route and forecast concepts
- explainable segment risk information
- stale-data simulation controls

## Run locally

Run the Streamlit app from this repository folder:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Or preview the standalone HTML without Streamlit:

```powershell
python -m http.server 8000
```

Then open http://127.0.0.1:8000/flood-intelligence.html.

## Deploy with Streamlit Community Cloud

Push this repository to GitHub, then create an app in Streamlit Community Cloud
using `streamlit_app.py` as the entry point. Streamlit installs the dependency
from `requirements.txt`; keep `flood-intelligence.html` in the same repository
root so the app can load it.

## Quick guide

1. Choose a ward from the menu at the top-right; every ward profile is illustrative.
2. On the map page, move the forecast slider and select a colored street or marker to read its risk explanation.
3. In **Safer routes**, choose an origin and destination, then compare the shortest road route with the flood-aware alternative. The gray dashed line is the shortest route; the blue line is the flood-aware route.
4. **Alert hub** and **Event replay** are previews and simulations, not live services.

Risk colors are estimates, not live warnings. The confidence score describes sample-data coverage, not certainty.

## Data notice

All values, rainfall, freshness times, geometry, and validation figures are illustrative sample data. The OpenStreetMap basemap and returned street geometry use real OpenStreetMap road data. Route waypoints are generated from an illustrative software graph and snapped to nearby roads by the public `routing.openstreetmap.de` service; they do not represent verified addresses, closures, or flood conditions. The routing service is third-party infrastructure and may be unavailable or rate-limited; if it fails, the app shows an error instead of drawing a straight-line substitute. This prototype is not connected to municipal or emergency warning systems and is not suitable for real-world navigation or emergency decisions.
