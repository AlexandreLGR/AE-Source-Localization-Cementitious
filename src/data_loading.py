"""2D DEMO: simulated hits stand in for the acquisition export. All values are made up."""
import numpy as np

PLATE = np.array([30.0, 20.0])  # cm
SENSORS = np.array([[0, 0], [30, 0], [30, 20], [0, 20]], float)
VELOCITY = 0.3  # cm/µs
EVENT_SPACING = 10_000.0  # µs


def travel_times(source):
    return np.linalg.norm(SENSORS - source, axis=1) / VELOCITY


def simulate_hits(n_events=20, noise=0.5, seed=0):
    """Return (sources, hits), hits being (time in µs, channel) pairs sorted by time."""
    rng = np.random.default_rng(seed)
    sources = rng.uniform(0.1, 0.9, (n_events, 2)) * PLATE
    hits = []
    for k, source in enumerate(sources):
        times = k * EVENT_SPACING + travel_times(source) + rng.normal(0, noise, len(SENSORS))
        hits += [(t, channel) for channel, t in enumerate(times)]
    return sources, sorted(hits)
