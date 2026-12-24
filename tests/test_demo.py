"""Checks of the 2D demo. Run from the repository root: python -m pytest"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pytest

from demo.run import NOISE, one_test
from src.ae_analysis import START, simulate_bursts
from src.calibration import calibrate
from src.data_loading import SENSORS, TRUE_DELAYS, TRUE_VELOCITY, distances, simulate_hits
from src.error_map import expected_error
from src.hit_grouping import group_hits
from src.picking import aic_onset, threshold_onset
from src.quality_score import quality_class
from src.tdoa_solver import locate

SLOWNESS = 1 / TRUE_VELOCITY
NO_DELAY = np.zeros(len(SENSORS))


def test_grouping_keeps_first_hit_and_drops_small_groups():
    hits = [(0, 0), (1, 1), (2, 2), (3, 3), (4, 0), (10_000, 0), (10_001, 1)]
    events = group_hits(hits)
    assert len(events) == 1
    assert events[0][0] == 0
    assert np.isnan(events[0][4:]).all()


def test_noise_free_events_are_recovered():
    sources, hits = simulate_hits(30, noise=0, seed=3, late_hits=False)
    events = group_hits(hits)
    calibration = calibrate(events)
    assert 1 / calibration.slowness == pytest.approx(TRUE_VELOCITY, abs=1e-3)
    assert calibration.delays == pytest.approx(TRUE_DELAYS, abs=0.1)
    found = [locate(times, calibration.slowness, calibration.delays)[0] for times in events]
    assert np.linalg.norm(found - sources, axis=1).max() < 0.1  # cm


def test_emission_time_does_not_change_the_position():
    times = distances([12, 7]) * SLOWNESS
    assert locate(times + 1234.5, SLOWNESS, NO_DELAY)[0] == pytest.approx([12, 7], abs=1e-3)


def test_uncertainty_and_classes_are_realistic():
    with ProcessPoolExecutor(2) as pool:
        errors, raw, inside, classes = map(np.concatenate, zip(*pool.map(one_test, (1, 2))))
    assert 0.88 < np.mean(inside) <= 1  # 95 % expected
    assert np.median(errors) < np.median(raw)
    assert np.median(errors[classes == "A"]) < np.median(errors[classes == "C"])


def test_four_sensors_never_give_class_a():
    assert quality_class(rms=0, semi_axis=0.1, n_sensors=4) == "B"


def test_error_map_matches_simulated_errors():
    rng = np.random.default_rng(0)
    source = np.array([12.0, 7.0])
    times = distances(source) * SLOWNESS
    offsets = [locate(times + rng.normal(0, NOISE, len(times)), SLOWNESS, NO_DELAY, starts=[source])[0] - source
               for _ in range(1000)]
    measured = np.sqrt(np.mean(np.sum(np.square(offsets), axis=1)))
    assert expected_error(source[None], SENSORS, SLOWNESS, NOISE)[0] == pytest.approx(measured, rel=0.1)


def test_aic_dates_the_start_better_than_a_threshold():
    _, waves = simulate_bursts(200)
    aic = np.array([aic_onset(w) for w in waves]) - START
    threshold = np.array([threshold_onset(w) for w in waves]) - START
    assert np.median(np.abs(aic)) < np.nanmedian(np.abs(threshold))
    assert np.percentile(np.abs(aic), 95) < 15  # µs: the end of a burst is never taken for its start


def test_aic_is_not_fooled_by_a_flat_start():
    signal = np.random.default_rng(0).normal(0, 0.01, 400)
    signal[:30] = 0
    signal[200:] += np.sin(0.6 * np.arange(200))
    assert aic_onset(signal) == pytest.approx(200, abs=3)
