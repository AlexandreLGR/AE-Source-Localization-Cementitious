"""2D DEMO: least squares on arrival times, the emission time being an unknown of its own.

Subtracting the time of one sensor from all the others would remove that unknown, but the noise
of that sensor would then enter every equation. Here all the sensors carry the same weight.
"""
import numpy as np
from scipy.optimize import least_squares

from .data_loading import PLATE, SENSORS

STARTS = PLATE * [[0.5, 0.5], [0.25, 0.25], [0.75, 0.25], [0.75, 0.75], [0.25, 0.75]]


def locate(times, slowness, delays, starts=STARTS, sensors=SENSORS):
    """Return (position in cm, RMS residual in µs per degree of freedom).

    slowness is 1 / velocity (µs/cm), delays the trigger delay of each channel (µs).
    """
    seen = np.isfinite(times)
    sensors, arrivals = sensors[seen], (times - delays)[seen]
    arrivals = arrivals - arrivals.min()

    def residuals(p):
        return p[2] + slowness * np.hypot(*(sensors - p[:2]).T) - arrivals

    def jacobian(p):
        gap = p[:2] - sensors
        return np.column_stack([slowness * gap / np.maximum(np.hypot(*gap.T), 1e-9)[:, None], np.ones(len(gap))])

    bounds = ([0, 0, -np.inf], [*PLATE, np.inf])
    best = min((least_squares(residuals, [*xy, 0], jacobian, bounds) for xy in starts), key=lambda fit: fit.cost)
    return best.x[:2], float(np.sqrt(2 * best.cost / (len(arrivals) - 3)))
