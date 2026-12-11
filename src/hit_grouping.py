"""2D DEMO: naive grouping of the hits of one event."""
import numpy as np

from .data_loading import SENSORS

WINDOW = 500.0  # µs, chosen for the simulation only


def group_hits(hits):
    """Return one array of arrival times, indexed by channel, per event."""
    groups, start = [], -np.inf
    for time, channel in hits:
        if time - start > WINDOW:
            start = time
            groups.append({})
        groups[-1].setdefault(channel, time)  # first hit of each channel only
    # shortcut: keeps only events seen by every sensor, handle partial groups for real data
    channels = range(len(SENSORS))
    return [np.array([g[c] for c in channels]) for g in groups if len(g) == len(SENSORS)]
