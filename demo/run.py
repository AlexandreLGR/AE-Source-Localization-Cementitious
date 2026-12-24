"""2D DEMO of the pipeline. Run from the repository root: python -m demo.run"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import NamedTuple

import numpy as np

from src.ae_analysis import plot_analysis
from src.calibration import calibrate
from src.data_loading import SENSORS, TRUE_DELAYS, TRUE_VELOCITY, simulate_hits
from src.hit_grouping import group_hits
from src.plots import (animate_localization, plot_error_map, plot_error_vs_noise, plot_localization, plot_picking,
                       plot_sensor_error)
from src.quality_score import quality_class
from src.tdoa_solver import locate
from src.uncertainty import inside_ellipse, monte_carlo, semi_axis

NOISE = 2.0  # µs
EVENTS = 100  # per simulated test
SHOWN = 25  # on the map and the GIF


class Result(NamedTuple):
    found: np.ndarray
    covariances: list
    classes: np.ndarray


def simulate(noise, seed=0):
    sources, hits = simulate_hits(EVENTS, noise, seed)
    events = group_hits(hits)
    assert len(events) == len(sources), "grouping lost or split an event"
    return sources, events, calibrate(events)


def positions(events, slowness, delays):
    return np.array([locate(times, slowness, delays)[0] for times in events])


def error_mm(found, sources):
    return 10 * np.linalg.norm(found - sources, axis=1)


def analyse(events, calibration, seed=0):
    """Position, uncertainty and class of each event."""
    rng = np.random.default_rng(seed)
    found, covariances, classes = [], [], []
    for times in events:
        xy, rms = locate(times, calibration.slowness, calibration.delays)
        covariance = monte_carlo(xy, times, rms, calibration, rng)
        found.append(xy)
        covariances.append(covariance)
        classes.append(quality_class(rms, semi_axis(covariance), np.isfinite(times).sum()))
    return Result(np.array(found), covariances, np.array(classes))


def errors_mm(sources, events, calibration):
    """Errors when the delays are ignored (exact velocity), then with everything estimated."""
    raw = positions(events, 1 / TRUE_VELOCITY, np.zeros(len(TRUE_DELAYS)))
    return error_mm(raw, sources), error_mm(positions(events, calibration.slowness, calibration.delays), sources)


def median_errors(noise):
    """Median of both errors over four simulated tests."""
    return np.median(np.concatenate([errors_mm(*simulate(noise, seed)) for seed in range(4)], axis=1), axis=1)


def one_test(seed):
    """Errors (mm) with and without calibration, ellipse check and class of each event."""
    sources, events, calibration = simulate(NOISE, seed)
    result = analyse(events, calibration, seed)
    raw, errors = errors_mm(sources, events, calibration)
    inside = [inside_ellipse(true - xy, c) for true, xy, c in zip(sources, result.found, result.covariances)]
    return errors, raw, inside, result.classes


def sensor_error(offset):
    """Median error (mm) and ellipse check (%) when the sensors are not where the solver believes (offset in mm)."""
    errors, inside = [], []
    for seed in range(4):
        sources, hits = simulate_hits(EVENTS, NOISE, seed)
        events = group_hits(hits)
        rng = np.random.default_rng(seed)
        believed = SENSORS + rng.normal(0, offset / 10, SENSORS.shape)
        calibration = calibrate(events, sensors=believed)
        for true, times in zip(sources[:40], events):
            xy, rms = locate(times, calibration.slowness, calibration.delays, sensors=believed)
            covariance = monte_carlo(xy, times, rms, calibration, rng, draws=50, sensors=believed)
            errors.append(10 * np.linalg.norm(xy - true))
            inside.append(inside_ellipse(true - xy, covariance))
    return np.median(errors), 100 * np.mean(inside)


def main():
    folder = Path(__file__).parent
    print("2D DEMO - simulated data")

    sources, events, calibration = simulate(NOISE)
    result = analyse(events[:SHOWN], calibration)
    plot_localization(sources[:SHOWN], result, folder / "demo_2d.png")
    animate_localization(sources[:SHOWN], result, folder / "demo_2d.gif")
    plot_analysis(folder / "demo_2d_ae_analysis.png")
    plot_error_map(calibration.slowness, NOISE, folder / "demo_2d_error_map.png")

    spread = np.sqrt(calibration.covariance[0, 0]) / calibration.slowness
    velocity = 1e4 / calibration.slowness
    print(f"Velocity: {velocity:.0f} ± {velocity * spread:.0f} m/s (true value {1e4 * TRUE_VELOCITY:.0f})")
    print(f"Delays (µs): {calibration.delays.round(1)} (true values {TRUE_DELAYS})")

    levels = [0.5, 1, 2, 3, 4]  # µs
    offsets = [0, 2, 5, 10, 20]  # mm
    with ProcessPoolExecutor() as pool:
        medians = pool.map(median_errors, levels)
        displaced = pool.map(sensor_error, offsets)
        # Larger statistics: six simulated tests, each with its own calibration
        errors, raw, inside, classes = map(np.concatenate, zip(*pool.map(one_test, range(1, 7))))
    plot_error_vs_noise(levels, *np.transpose(list(medians)), folder / "demo_2d_noise.png")
    print(f"Over {len(errors)} events: median error {np.median(errors):.1f} mm ({np.median(raw):.1f} mm if the delays are ignored)")
    for name in "ABC":
        kept = errors[classes == name]
        print(f"  class {name}: {len(kept):3d} events, median {np.median(kept):.1f} mm, 95th percentile {np.percentile(kept, 95):.1f} mm")
    print(f"True source inside its 95 % ellipse: {100 * inside.mean():.0f} % of the events")

    displaced = list(displaced)
    plot_sensor_error(offsets, *np.transpose(displaced), folder / "demo_2d_sensor_error.png")
    print("Sensor position error (mm): median error, true sources inside their ellipse")
    for offset, (error, share) in zip(offsets, displaced):
        print(f"  {offset:2d}: {error:4.1f} mm, {share:.0f} %")

    for name, errors in plot_picking(folder / "demo_2d_picking.png").items():
        print(f"Picking, {name}: median error {np.nanmedian(errors):.0f} µs, 95th percentile {np.nanpercentile(np.abs(errors), 95):.0f} µs, "
              f"{np.isnan(errors).sum()} missed")


if __name__ == "__main__":
    main()
