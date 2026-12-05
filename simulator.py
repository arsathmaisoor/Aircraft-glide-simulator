"""Regional glide geometry classroom exercise. Python 3.8+."""
import json
import math
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AIRPORTS = json.loads((ROOT / "assets/airports.json").read_text(encoding="utf-8"))
LIMITS = {"height": (0, 12000), "ratio": (1, 40), "minimum": (0, 5000),
          "lat": (-5, 45), "lon": (55, 105)}

def distance_km(lat1, lon1, lat2, lon2):
    """Great-circle distance between two airport-map points."""
    radians = math.radians
    a = (math.sin(radians(lat2-lat1)/2)**2
         + math.cos(radians(lat1))*math.cos(radians(lat2))*math.sin(radians(lon2-lon1)/2)**2)
    return 12742 * math.asin(math.sqrt(min(1, a)))

def evaluate(inputs):
    if not isinstance(inputs, dict) or set(inputs) != set(LIMITS):
        raise ValueError("Enter all five scenario values.")
    for key, (low, high) in LIMITS.items():
        value = inputs[key]
        if type(value) not in (int, float) or not low <= value <= high:
            raise ValueError(f"{key} must be between {low} and {high}.")
    reach = inputs["height"] * inputs["ratio"] / 1000
    results = []
    for site in AIRPORTS:
        distance = distance_km(inputs["lat"], inputs["lon"], site["lat"], site["lon"])
        metres = max(r["ft"] for r in site["runways"]) * 0.3048
        reasons = []
        if distance > reach + 1e-10:
            reasons.append("Outside range")
        if metres + 1e-9 < inputs["minimum"]:
            reasons.append("Runway too short")
        results.append(dict(id=site["id"], distance=distance, eligible=not reasons,
                            reason=" · ".join(reasons) or "Within model limits"))
    results.sort(key=lambda r: (r["distance"], r["id"]))
    chosen = next((r for r in results if r["eligible"]), None)
    if chosen:
        chosen["reason"] = "Nearest qualifying airport"
    return {"reach": reach, "selected": chosen["id"] if chosen else None, "sites": results}

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, mime, data):
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        files = {"/": ("index.html", "text/html; charset=utf-8")}
        for name, mime in (("leaflet.js", "text/javascript"), ("leaflet.css", "text/css"),
                           ("airports.json", "application/json"), ("world.json", "application/json")):
            files["/assets/"+name] = ("assets/"+name, mime)
        if self.path not in files:
            self.send_error(404)
            return
        path, mime = files[self.path]
        self.reply(200, mime, (ROOT / path).read_bytes())

    def do_POST(self):
        if self.path != "/evaluate":
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 2048:
                raise ValueError("Invalid input size.")
            result = evaluate(json.loads(self.rfile.read(size)))
        except (ValueError, UnicodeError, RecursionError) as error:
            self.reply(400, "application/json", json.dumps({"error": str(error)}).encode())
            return
        self.reply(200, "application/json", json.dumps(result).encode())

    def log_message(self, *args):
        pass

if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"Open {url} in your browser. Press Ctrl+C to stop.", flush=True)
        if "--no-browser" not in sys.argv:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
