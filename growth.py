"""Summarize sampled growth traces without extrapolating beyond their measured range."""
from bisect import bisect_left
import csv
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
TARGETS = (0.2, 0.4, 0.6, 0.8)


def interpolate(points, thickness):
    """Linearly interpolate between adjacent sampled positions; forbid extrapolation."""
    positions = [pair[0] for pair in points]
    if not positions[0] <= thickness <= positions[-1]:
        return None
    i = bisect_left(positions, thickness)
    if positions[i] == thickness:
        return points[i][1]
    x0, y0 = points[i - 1]
    x1, y1 = points[i]
    return y0 + (y1 - y0) * (thickness - x0) / (x1 - x0)


def regression_slope(points, low, high):
    """Slope in GPa from N/m versus µm, pooling only this trace's eligible samples."""
    window = [(x, y) for x, y in points if low - 1e-10 <= x <= high + 1e-10]
    if len(window) < 3:
        return None
    xbar = mean(x for x, _ in window)
    ybar = mean(y for _, y in window)
    denominator = sum((x - xbar) ** 2 for x, _ in window)
    return sum((x - xbar) * (y - ybar) for x, y in window) / denominator / 1000


def summarize(rows):
    by_pressure = {}
    for row in rows:
        by_pressure.setdefault(float(row["pressure_torr"]), []).append(
            (float(row["thickness_um"]), float(row["force_N_per_m"]))
        )
    endpoints, windows = [], []
    for pressure, points in sorted(by_pressure.items()):
        points = sorted(points)
        if len(set(x for x, _ in points)) != len(points):
            raise ValueError(f"Duplicate thickness in curve for {pressure:g} Torr.")
        for thickness in TARGETS:
            force = interpolate(points, thickness)
            if force is not None:
                endpoints.append(dict(pressure_torr=pressure, thickness_um=thickness,
                                      force_N_per_m=round(force, 2),
                                      mean_growth_stress_GPa=round(force / thickness / 1000, 4)))
        for center in (0.2, 0.4, 0.6):
            for width in (0.15, 0.20, 0.25):
                low, high = center - width/2, center + width/2
                if low < points[0][0] or high > points[-1][0]:
                    continue
                slope = regression_slope(points, low, high)
                if slope is not None:
                    windows.append(dict(pressure_torr=pressure, window_center_um=center,
                                        window_width_um=width, incremental_stress_GPa=round(slope, 4)))
    return endpoints, windows


def main():
    with (ROOT / "data/growth-traces.csv").open(newline="",encoding="utf-8-sig") as f:
        endpoints, windows = summarize(csv.DictReader(f))
    if not endpoints or not windows:
        raise ValueError("Trace coverage insufficient for endpoint and window estimates.")
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    for name, records in [("growth-endpoints",endpoints),("growth-windows",windows)]:
        with (out / f"{name}.csv").open("w", newline="", encoding="utf8") as f:
            writer = csv.DictWriter(f, fieldnames=records[0])
            writer.writeheader()
            writer.writerows(records)


if __name__ == "__main__":
    main()
