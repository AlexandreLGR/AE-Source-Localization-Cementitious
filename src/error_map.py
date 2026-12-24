"""2D DEMO: position error to expect at each point of the plate, before any test, for a sensor layout."""
import numpy as np


def expected_error(points, sensors, slowness, noise):
    """RMS position error (cm) at each point, from the arrival-time noise (µs) alone.

    First-order propagation: how much the arrival times change when the source moves tells how
    much a timing error moves the source. Delays, velocity and sensor positions are taken as exact.
    """
    gap = points[:, None] - sensors
    direction = gap / np.maximum(np.linalg.norm(gap, axis=2, keepdims=True), 1e-9)
    jacobian = np.concatenate([slowness * direction, np.ones((*gap.shape[:2], 1))], axis=2)
    covariance = noise**2 * np.linalg.pinv(np.swapaxes(jacobian, 1, 2) @ jacobian)
    return np.sqrt(covariance[:, 0, 0] + covariance[:, 1, 1])
