"""2D DEMO: date the start of a wave on its waveform, with a threshold or with the AIC criterion."""
import numpy as np


def threshold_onset(signal, threshold=0.1):
    """First sample above a fixed threshold (V), as an acquisition system does. NaN if never reached."""
    above = np.abs(signal) > threshold
    return float(above.argmax()) if above.any() else np.nan


def aic_onset(signal):
    """Sample that best splits the signal into noise, then wave (Akaike criterion, Maeda 1985).

    The signal is cut at its peak: past it, the end of the burst is a second split that can win.
    NaN if the peak comes too early to leave any noise before the wave.
    """
    signal = signal[:np.abs(signal).argmax() + 1]
    n = len(signal)
    if n < 30:
        return np.nan
    k = np.arange(10, n - 10)  # both sides need a few samples for a variance
    total, squares = np.cumsum(signal), np.cumsum(signal**2)
    before = squares[k - 1] / k - (total[k - 1] / k) ** 2
    after = (squares[-1] - squares[k - 1]) / (n - k) - ((total[-1] - total[k - 1]) / (n - k)) ** 2
    floor = 1e-8  # V²: a perfectly flat segment has no variance, and log(0) would always win
    return float(k[np.argmin(k * np.log(np.maximum(before, floor)) + (n - k - 1) * np.log(np.maximum(after, floor)))])
