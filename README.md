# South Asia aircraft glide simulator

Extract the ZIP, open a terminal in the Landing_Site_Simulator folder, then run `py simulator.py` on Windows or `python3 simulator.py` on Mac/Linux. Use Python 3.8 or newer. Your browser opens automatically. Keep the terminal open and use Ctrl+C to stop. All map, airport and software assets are bundled for offline use.

## Explore 208 airports
The regional view shows all airports. Search by airport name, city, IATA or dataset identifier, or filter by country. Filters only change the directory and visible markers. The model always considers all 208 airports. Click an airport to see its reference coordinates and every included runway, with published feet and converted metres. Click open map space to reposition the aircraft. Aircraft view zooms to the glide circle.

## Try the demonstration
The default start is about 10 km north of Karachi’s Jinnah International. At 1,500 m and a 10:1 ratio, the simulated range is 15 km. With the minimum runway length set to 1,200 m, the model selects Karachi. Change height to 400 m and press Update simulation. Range falls to 4 km and no catalogued airport qualifies. Use the preset menu to repeat the exercise near another airport.

## Model
Height is measured above a uniform model plane, not sea level. Range in km = height in m × glide ratio / 1,000. Distances are great-circle distances (haversine, Earth radius 6,371 km) to published airport reference points. The model selects the closest airport within range that has a sufficiently long runway, using unrounded lengths. Identifiers break exact distance ties. This is a classroom geometry exercise. Terrain, weather, field elevations, approach paths, declared landing distances, runway availability and operational restrictions are outside scope.

## Data and attribution
Snapshot downloaded 21 November 2026. The catalog joins airports.csv id to runways.csv airport_ref. It includes airports listed with scheduled service in Pakistan (22), India (115), Myanmar (22), Nepal (16), Maldives (9), Bangladesh (8), Sri Lanka (7), Afghanistan (6) and Bhutan (3). Only small, medium or large airports with a positive published runway length and at least one runway marked open in the dataset are included. Water runways are excluded. Scheduled service and open flags describe the dataset snapshot, not live status. Physical runway length is converted at 0.3048 m/ft and rounded to metres for display. Airport coordinates identify the airport reference point, not a threshold.

- Airport and runway data (public domain): https://ourairports.com/data/
- Field definitions: https://ourairports.com/help/data-dictionary.html
- Source tables: https://davidmegginson.github.io/ourairports-data/airports.csv and https://davidmegginson.github.io/ourairports-data/runways.csv
- Offline map: Natural Earth 1:110m Admin 0 countries (public domain). Boundaries and coastlines are generalized. https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/
- Map library: Leaflet 1.9.4, BSD-2-Clause. License included in assets.

## Development
simulator.py serves the local application and calculates results. index.html implements the user interface. assets contains the geographic data and Leaflet. Run `python3 -m unittest -v` or `py -m unittest -v` to test the model and catalogue.
