"""2D DEMO: generic least squares on arrival-time differences (not the research solver)."""
from scipy.optimize import least_squares

from .data_loading import PLATE, travel_times


def residuals(xy, times):
    """Predicted minus measured time differences: the emission instant cancels out."""
    predicted = travel_times(xy)
    return (predicted - predicted[0]) - (times - times[0])


def locate(times):
    # shortcut: single start at the centre, use several starts for other sensor layouts
    return least_squares(residuals, PLATE / 2, bounds=([0, 0], PLATE), args=(times,)).x
