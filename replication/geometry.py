"""GEO-01. Kąt bezwzględny w przestrzeni i po rzucie ortogonalnym na XY."""
import argparse
import json
import math
from pathlib import Path

SOURCE = Path(__file__).with_name("coordinates.json")
# Próg odpowiada bezwymiarowym długościom w tym ćwiczeniu.
MIN_LENGTH = 1e-12


def points3(points):
    """Trzy trójwymiarowe punkty. Punktem środkowym jest wierzchołek kąta."""
    if not isinstance(points, (list, tuple)) or len(points) != 3:
        raise ValueError("Potrzebne są trzy punkty.")
    for p in points:
        if not isinstance(p, (list, tuple)) or len(p) != 3:
            raise ValueError("Każdy punkt wymaga trzech współrzędnych.")
        if any(type(x) not in (int, float) or not math.isfinite(x) for x in p):
            raise ValueError("Współrzędne muszą być skończonymi liczbami.")
    return points


def angle(points):
    """Kąt A–B–C w stopniach z atan2 modułu iloczynu wektorowego i iloczynu skalarnego."""
    a, b, c = points3(points)
    u, v = [[x - y for x, y in zip(q, b)] for q in (a, c)]
    if min(math.hypot(*u), math.hypot(*v)) < MIN_LENGTH:
        raise ValueError("Co najmniej jedno ramię ma pomijalną długość.")
    cross = (u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0])
    dot = sum(x*y for x, y in zip(u, v))
    return math.degrees(math.atan2(math.hypot(*cross), dot))


def rotate_x(points, tilt):
    """Sztywny obrót wokół osi X."""
    if not math.isfinite(tilt):
        raise ValueError("Kąt obrotu musi być skończony.")
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    return [(x, y*c-z*s, y*s+z*c) for x, y, z in points3(points)]


def projection(points):
    projected = [(x, y, 0) for x, y, _ in points3(points)]
    if any(math.dist(projected[i], projected[1]) < MIN_LENGTH for i in (0, 2)):
        return None
    return angle(projected)


def analyze(path=SOURCE, tilt=90):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if (data["case"], data["unit"], data["kind"]) != (
        "GEO-01", "normalized", "idealized_teaching_models"
    ):
        raise ValueError("Nieznany zestaw lub jednostki.")
    expected = {"H2O": ["H","O","H"], "CO2": ["O","C","O"]}
    results = {}
    for model in data["models"]:
        key, pts = model["id"], model["points"]
        if key in results or key not in expected or model["atoms"] != expected[key]:
            raise ValueError("Błędny identyfikator, kolejność atomów lub powtórzenie modelu.")
        rotated = rotate_x(pts, tilt)
        results[key] = {"before_3d_deg": angle(pts), "after_3d_deg": angle(rotated),
                        "projected_xy_deg": projection(rotated)}
    if set(expected) != set(results):
        raise ValueError("Brakuje jednego z wymaganych modeli.")
    return {"case": data["case"], "tilt_x_deg": tilt, "results": results}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--tilt", type=float, default=90, help="Obrót wokół osi X w stopniach")
    cli.add_argument("--input", type=Path, default=SOURCE, help="Dane w formacie GEO-01")
    opts = cli.parse_args()
    try:
        print(json.dumps(analyze(opts.input, opts.tilt), indent=2, allow_nan=False))
    except (OSError, KeyError, TypeError, ValueError, OverflowError) as err:
        cli.error(str(err))
