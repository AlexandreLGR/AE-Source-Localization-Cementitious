"""2D DEMO: group the hits of one event within a fixed time window."""
import numpy as np

from .data_loading import SENSORS

WINDOW = 500.0  # µs, longer than any travel time in the simulated plate
MIN_SENSORS = 4  # 3 unknowns (x, y, emission time), so 4 hits leave one to check the fit


def group_hits(hits):
    """Return one row of arrival times per event, indexed by channel, NaN where a sensor missed it."""
    groups, start = [], -np.inf
    for time, channel in hits:
        if time - start > WINDOW:
            start = time
            groups.append(np.full(len(SENSORS), np.nan))
        if np.isnan(groups[-1][channel]):  # first hit of each channel only
            groups[-1][channel] = time
    return np.array([g for g in groups if np.isfinite(g).sum() >= MIN_SENSORS])
