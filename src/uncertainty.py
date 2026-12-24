"""2D DEMO: Monte Carlo uncertainty of each source, on the arrival times, the velocity and the delays."""
import numpy as np

from .data_loading import SENSORS
from .tdoa_solver import locate

CHI2_95 = 5.991  # 95 % quantile, 2 degrees of freedom


def monte_carlo(xy, times, rms, calibration, rng, draws=100, sensors=SENSORS):
    """Covariance (cm²) of the position when the inputs move within their own uncertainty."""
    sigma = max(rms, calibration.noise)  # an event that fits badly gets a larger uncertainty
    centre = np.append(calibration.slowness, calibration.delays[:-1])
    cloud = [locate(times + rng.normal(0, sigma, len(times)), p[0], np.append(p[1:], 0), starts=[xy], sensors=sensors)[0]
             for p in rng.multivariate_normal(centre, calibration.covariance, draws)]
    return np.cov(np.transpose(cloud))


def semi_axis(covariance):
    """Half length (cm) of the 95 % ellipse along its longest direction."""
    return float(np.sqrt(CHI2_95 * np.linalg.eigvalsh(covariance)[-1]))


def inside_ellipse(offset, covariance):
    return bool(offset @ np.linalg.solve(covariance, offset) <= CHI2_95)
