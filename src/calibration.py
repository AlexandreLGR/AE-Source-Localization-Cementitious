"""2D DEMO: estimate the wave velocity and the trigger delay of each channel from the events themselves.

Everything is fitted together: one slowness, one delay per channel and (x, y, emission time) for
each event. This works here because the sensors surround the plate. With sensors on one side of
the sources, velocity and delays compensate each other and need an independent measurement.
"""
from typing import NamedTuple

import numpy as np
from scipy.optimize import least_squares

from .data_loading import PLATE, SENSORS
from .tdoa_solver import locate

N = len(SENSORS)


class Calibration(NamedTuple):
    slowness: float  # µs/cm
    delays: np.ndarray  # µs, last channel = reference
    covariance: np.ndarray  # of (slowness, delays except the reference)
    noise: float  # µs, spread of the arrival times


def calibrate(events, max_events=100, sensors=SENSORS):
    """Use the events seen by every sensor. The robust loss limits the weight of late hits."""
    times = events[np.isfinite(events).all(axis=1)][:max_events]
    times = times - times.min(axis=1, keepdims=True)
    n = len(times)

    def residuals(p):
        delays, xyt = np.append(p[1:N], 0), p[N:].reshape(n, 3)
        travel = p[0] * np.linalg.norm(sensors - xyt[:, None, :2], axis=2)
        return (xyt[:, 2:] + travel + delays - times).ravel()

    start = np.concatenate([[4.0], np.zeros(N - 1), np.tile([*PLATE / 2, 0], n)])  # 4 µs/cm = 2500 m/s
    low = np.concatenate([[1.0], np.full(N - 1, -60), np.tile([0, 0, -np.inf], n)])
    high = np.concatenate([[15.0], np.full(N - 1, 60), np.tile([*PLATE, np.inf], n)])
    fit = least_squares(residuals, start, bounds=(low, high), x_scale="jac", loss="soft_l1", f_scale=2.0)

    slowness, delays = fit.x[0], np.append(fit.x[1:N], 0)
    # Median over the events, so a few late hits do not inflate the noise estimate.
    # 0.789 is the median of a chi-square variable with 3 degrees of freedom, divided by 3.
    rms = [locate(t, slowness, delays, starts=[xy], sensors=sensors)[1] for t, xy in zip(times, fit.x[N:].reshape(n, 3)[:, :2])]
    noise = float(np.median(rms) / np.sqrt(0.789) * np.sqrt(3 * n / (3 * n - N)))
    covariance = noise**2 * np.linalg.pinv(fit.jac.T @ fit.jac)[:N, :N]
    return Calibration(slowness, delays, covariance, noise)
