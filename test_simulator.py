import unittest
from simulator import AIRPORTS, distance_km, evaluate

def scenario(**changes):
    return evaluate(dict(dict(height=1500, ratio=10, minimum=1200,
                              lat=24.9965, lon=67.160797), **changes))

class RegionalTests(unittest.TestCase):
    def test_geography(self):
        self.assertAlmostEqual(distance_km(0,0,0,1),111.195,places=3)
        self.assertAlmostEqual(distance_km(30,70,30,70),0)
    def test_catalog(self):
        self.assertEqual(len(AIRPORTS),208)
        self.assertEqual(len({a["id"] for a in AIRPORTS}),208)
        self.assertEqual(len({a["country"] for a in AIRPORTS}),9)
        for a in AIRPORTS:
            self.assertTrue(-5<=a["lat"]<=45 and 55<=a["lon"]<=105)
            self.assertGreater(min(r["ft"] for r in a["runways"]),0)
            self.assertEqual(a["runways"][0]["ft"],max(r["ft"] for r in a["runways"]))
    def test_karachi_demo(self):
        self.assertEqual(scenario()["selected"],"OPKC")
        self.assertIsNone(scenario(height=400)["selected"])
    def test_zero_distance_and_runway_boundary(self):
        a=next(a for a in AIRPORTS if a["id"]=="OPKC")
        values=dict(lat=a["lat"],lon=a["lon"],height=0,minimum=11155*.3048)
        self.assertEqual(scenario(**values)["selected"],"OPKC")
        values["minimum"]+=0.01
        self.assertIsNone(scenario(**values)["selected"])
    def test_every_preset(self):
        for a in AIRPORTS:
            result=scenario(lat=a["lat"]+.09,lon=a["lon"],minimum=0)
            self.assertIsNotNone(result["selected"])
    def test_invalid(self):
        for changes in [dict(lat=55),dict(lon=0),dict(height=-1),dict(ratio=float('nan'))]:
            with self.assertRaises(ValueError):
                scenario(**changes)
if __name__=="__main__":
    unittest.main()
