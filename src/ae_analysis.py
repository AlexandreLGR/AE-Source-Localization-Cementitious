"""2D DEMO: acoustic emission parameters and time-frequency map on simulated bursts."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import spectrogram

FS = 1e6  # Hz, same sampling rate as the research acquisition
N = 1024  # samples per waveform
START = 256  # sample where each simulated wave starts (pre-trigger)


def simulate_bursts(n_hits=600, seed=1):
    """Decaying sine bursts with random frequency, amplitude and decay, plus noise (made up)."""
    rng = np.random.default_rng(seed)
    t = np.arange(N) / FS
    freq = rng.gamma(4, 30e3, n_hits).clip(15e3, 450e3)  # Hz
    amp = rng.uniform(0.05, 1.0, n_hits)  # V
    decay = rng.uniform(60e-6, 250e-6, n_hits)  # s
    rise = rng.uniform(5e-6, 80e-6, n_hits)  # s, slow rise gives a high RA
    start = START / FS
    after = np.clip(t - start, 0, None)
    envelope = (1 - np.exp(-after / rise[:, None])) * np.exp(-after / decay[:, None])
    waves = amp[:, None] * envelope / envelope.max(axis=1, keepdims=True) * np.sin(2 * np.pi * freq[:, None] * t)
    waves[:, t < start] = 0
    return t, waves + rng.normal(0, 0.01, waves.shape)


def parameters(t, waves):
    """Amplitude (V), RA = rise time / amplitude (µs/V) and average frequency (kHz) of each burst."""
    peak = np.abs(waves).argmax(axis=1)
    amp = np.abs(waves).max(axis=1)
    onset = (np.abs(waves) > 0.1 * amp[:, None]).argmax(axis=1)  # first crossing of 10 % of the peak
    rise = (peak - onset) / FS * 1e6
    zero_crossings = (np.diff(np.sign(waves[:, START:]), axis=1) != 0).sum(axis=1)
    freq = zero_crossings / (2 * (N - START) / FS) / 1e3  # kHz
    return amp, rise / amp, freq


def plot_analysis(path):
    t, waves = simulate_bursts()
    amp, ra, freq = parameters(t, waves)
    fig, (left, right) = plt.subplots(1, 2, figsize=(13, 5))

    points = left.scatter(ra, freq, c=amp, cmap="viridis", marker="x", s=14)
    fig.colorbar(points, ax=left, label="amplitude (V)")
    left.set(xlabel="RA (µs/V)", ylabel="average frequency (kHz)", xscale="log")
    left.set_title("RA - average frequency (simulated bursts)")
    left.grid(alpha=0.3)

    f, times, power = spectrogram(waves, fs=FS, nperseg=128, noverlap=112, axis=-1)
    mean_map = power.mean(axis=0)
    mesh = right.pcolormesh(times * 1e3, f / 1e3, mean_map, cmap="inferno", shading="auto")
    fig.colorbar(mesh, ax=right, label="mean power (a.u.)")
    right.set(xlabel="time (ms)", ylabel="frequency (kHz)")
    right.set_title("Mean spectrogram (a wavelet in the research)")

    fig.suptitle("2D DEMO - simulated data, not research results")
    fig.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
