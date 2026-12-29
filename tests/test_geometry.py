"""Testy GEO-01, wyłącznie biblioteka standardowa."""
import json
import math
import tempfile
import unittest
from pathlib import Path
from replication.geometry import SOURCE, analyze, angle, projection, rotate_x


class GeometryTest(unittest.TestCase):
    def test_reference_cases(self):
        ref = json.loads(SOURCE.with_name("reference.json").read_text(encoding="utf-8"))
        self.assertEqual(ref["absolute_tolerance"], 1e-6)
        self.assertEqual([x["tilt_x_deg"] for x in ref["expected"]], [0, 45, 90])
        for item in ref["expected"]:
            trial = analyze(tilt=item["tilt_x_deg"])
            self.assertEqual(trial["case"], ref["case"])
            for name in ("H2O", "CO2"):
                actual = trial["results"][name]
                keys = ["before_3d_deg", "after_3d_deg", "projected_xy_deg"]
                self.assertEqual(len(item[name]), len(keys))
                for key, value in zip(keys, item[name]):
                    self.assertAlmostEqual(actual[key], value, delta=ref["absolute_tolerance"])

    def test_independent_planar_formula(self):
        # Druga ścieżka obliczeń korzysta z połowy kąta oraz symetrii H2O.
        for tilt in (0, 15, 30, 45, 60, 75, 90, 130, 180):
            alpha = math.radians(104.5 / 2)
            predicted = 2 * math.degrees(math.atan2(
                math.sin(alpha), abs(math.cos(alpha) * math.cos(math.radians(tilt)))
            ))
            actual = analyze(tilt=tilt)["results"]["H2O"]["projected_xy_deg"]
            self.assertAlmostEqual(actual, predicted, delta=1e-6)

    def test_distance_and_angle_invariant(self):
        model = [[-0.8, 0.5, 0.2], [0, 0, 0], [1, -0.5, 0.4]]
        for tilt in range(-180, 181, 5):
            out = rotate_x(model, tilt)
            self.assertAlmostEqual(angle(model), angle(out), delta=1e-9)
            for i, j in [(0, 1), (0, 2), (1, 2)]:
                self.assertAlmostEqual(math.dist(model[i], model[j]), math.dist(out[i], out[j]))

    def test_rotation_can_hide_bond(self):
        self.assertIsNone(projection([(0, 0, 1), (0, 0, 0), (1, 0, 0)]))

    def test_translation(self):
        self.assertAlmostEqual(angle([(2, 1, 4), (1, 1, 4), (1, 1, 7)]), 90.0)

    def test_bad_coordinates(self):
        for invalid in [(0,0,0), (math.inf,1,1), (math.nan,0,1), (0,1), ("x",1,2)]:
            with self.assertRaises(ValueError):
                angle([invalid, (0,0,0), (2,1,0)])

    def test_bad_metadata(self):
        original = json.loads(SOURCE.read_text(encoding="utf-8"))
        for change in [{"unit": "angstrom"}, {"models": original["models"][:1]},
                       {"models": [original["models"][0]] * 2}]:
            with tempfile.TemporaryDirectory() as tmp:
                file = Path(tmp)/"bad.json"
                file.write_text(json.dumps({**original, **change}), encoding="utf-8")
                with self.assertRaises(ValueError):
                    analyze(path=file)


if __name__ == "__main__":
    unittest.main()
