"""2D DEMO: plain residual score."""
import numpy as np

from .tdoa_solver import residuals


def quality_score(position, times):
    """RMS residual in µs: lower means a more consistent solution."""
    return float(np.sqrt(np.mean(residuals(position, times) ** 2)))
