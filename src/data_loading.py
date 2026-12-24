"""2D DEMO: simulated hits stand in for the acquisition export. All values are made up."""
import numpy as np

PLATE = np.array([30.0, 20.0])  # cm
SENSORS = np.array([[0, 0], [15, 0], [30, 0], [30, 20], [15, 20], [0, 20]], float)
EVENT_SPACING = 10_000.0  # µs

# Hidden from the solver, which has to estimate them (see calibration.py)
TRUE_VELOCITY = 0.3  # cm/µs, i.e. 3000 m/s
TRUE_DELAYS = np.array([9.0, -4.0, 3.0, 15.0, -6.0, 0.0])  # µs, late or early trigger of each channel


def distances(xy):
    return np.linalg.norm(SENSORS - xy, axis=1)


def simulate_hits(n_events=40, noise=2.0, seed=0, late_hits=True):
    """Return (sources, hits), hits being (time in µs, channel) pairs sorted by time.

    As in a real test, up to two sensors miss an event, and one event in ten has a hit
    dated much too late (weak signal crossing the threshold after the true onset).
    """
    rng = np.random.default_rng(seed)
    sources = rng.uniform(0.1, 0.9, (n_events, 2)) * PLATE
    hits = []
    for k, source in enumerate(sources):
        times = k * EVENT_SPACING + distances(source) / TRUE_VELOCITY + TRUE_DELAYS
        times += rng.normal(0, noise, len(SENSORS))
        if late_hits and rng.random() < 0.1:
            times[rng.integers(len(SENSORS))] += rng.uniform(10, 30)
        missed = rng.choice(len(SENSORS), rng.choice(3, p=[0.6, 0.25, 0.15]), replace=False)
        hits += [(t, channel) for channel, t in enumerate(times) if channel not in missed]
    return sources, sorted(hits)
