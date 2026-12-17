"""2D DEMO: plain residual score."""
import numpy as np

from .tdoa_solver import residuals


def quality_score(position, times):
    """RMS residual in µs: lower means a more consistent solution."""
    return float(np.sqrt(np.mean(residuals(position, times) ** 2)))


def quality_class(score):
    """A, B or C from the residual alone. Thresholds suit the simulated noise (0.5 µs) only."""
    return "A" if score <= 0.2 else "B" if score <= 0.4 else "C"
