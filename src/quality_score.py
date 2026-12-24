"""2D DEMO: quality class of a located event."""


def quality_class(rms, semi_axis, n_sensors):
    """A (reliable), B (usable) or C (doubtful). Thresholds chosen for this simulation only.

    Four sensors leave a single check on the fit, too little for class A.
    """
    if n_sensors >= 5 and rms <= 4.0 and semi_axis <= 2.0:  # µs, cm
        return "A"
    if rms <= 6.0 and semi_axis <= 4.0:
        return "B"
    return "C"
