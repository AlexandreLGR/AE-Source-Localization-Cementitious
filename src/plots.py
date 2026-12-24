"""2D DEMO: figures of the localization, of its sources of error and of arrival picking."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import BoundaryNorm
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Ellipse

from .ae_analysis import START, simulate_bursts
from .data_loading import PLATE, SENSORS
from .error_map import expected_error
from .picking import aic_onset, threshold_onset
from .uncertainty import CHI2_95

TITLE = "2D DEMO - simulated data, not research results"
COLORS = {"A": "tab:green", "B": "tab:orange", "C": "tab:gray"}


def _ellipse(xy, covariance, color):
    values, vectors = np.linalg.eigh(covariance)
    width, height = 2 * np.sqrt(CHI2_95 * values)
    angle = np.degrees(np.arctan2(vectors[1, 0], vectors[0, 0]))
    return Ellipse(xy, width, height, angle=angle, facecolor=color, edgecolor=color, alpha=0.25)


def _map(sources, result):
    """Draw the full map. Return the figure and, for each event, its artists."""
    fig, ax = plt.subplots(figsize=(9, 6.5))
    ax.scatter(*SENSORS.T, marker="s", s=90, color="black", label="sensors", clip_on=False, zorder=3)
    ax.set(xlim=(0, PLATE[0]), ylim=(0, PLATE[1]), aspect="equal", xlabel="x (cm)", ylabel="y (cm)", title=TITLE)
    ax.scatter([], [], marker="+", color="black", label="true source")
    for name, color in COLORS.items():
        ax.scatter([], [], color=color, label=f"class {name} ({(result.classes == name).sum()})")
    ax.add_patch(Ellipse((-9, -9), 1, 1, color="gray", alpha=0.25, label="95 % ellipse"))
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=6, columnspacing=1.0, handletextpad=0.4)

    events = []
    for true, xy, covariance, name in zip(sources, result.found, result.covariances, result.classes):
        events.append([ax.add_patch(_ellipse(xy, covariance, COLORS[name])),
                       *ax.plot(*xy, "o", ms=5, color=COLORS[name]),
                       *ax.plot(*true, "+", ms=8, color="black")])
    return fig, events


def plot_localization(sources, result, path):
    fig, _ = _map(sources, result)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def animate_localization(sources, result, path):
    """GIF: events appear one by one, then the full map is held for a moment."""
    fig, events = _map(sources, result)
    fig.tight_layout()

    def frame(k):
        for i, artists in enumerate(events):
            for artist in artists:
                artist.set_visible(i <= k)

    FuncAnimation(fig, frame, frames=len(events) + 12).save(path, writer=PillowWriter(fps=5), dpi=80)
    plt.close(fig)


def plot_error_vs_noise(noise_levels, raw, calibrated, path):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(noise_levels, raw, "s--", color="tab:red", label="trigger delays ignored, exact velocity")
    ax.plot(noise_levels, calibrated, "o-", color="tab:blue", label="delays and velocity estimated from the events")
    ax.set(xlabel="arrival-time noise, standard deviation (µs)", ylabel="median position error (mm)", title=TITLE)
    ax.set_ylim(0)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_error_map(slowness, noise, path):
    """Expected error over the plate for two layouts of six sensors."""
    x, y = np.meshgrid(np.linspace(0, PLATE[0], 121), np.linspace(0, PLATE[1], 81))
    points = np.column_stack([x.ravel(), y.ravel()])
    levels = [4, 4.5, 5, 5.5, 6, 8, 12, 16, 24, 32, 40]  # mm, finer where both layouts are good
    one_side = np.column_stack([np.linspace(0, PLATE[0], 6), np.zeros(6)])
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.6), layout="constrained")
    for ax, sensors, name in ((axes[0], SENSORS, "sensors around the plate"), (axes[1], one_side, "same sensors on one side")):
        error = 10 * expected_error(points, sensors, slowness, noise).reshape(x.shape)
        image = ax.contourf(x, y, error, levels=levels, norm=BoundaryNorm(levels, 256, extend="max"), cmap="viridis_r", extend="max")
        ax.scatter(*sensors.T, marker="s", s=70, color="black", clip_on=False, zorder=3)
        ax.set(xlim=(0, PLATE[0]), ylim=(0, PLATE[1]), aspect="equal", xlabel="x (cm)", ylabel="y (cm)",
               title=f"{name}: median {np.median(error):.0f} mm")
    fig.colorbar(image, ax=axes, label=f"expected error (mm), {noise:.0f} µs noise")
    fig.suptitle(TITLE)
    fig.savefig(path, dpi=130)
    plt.close(fig)


def plot_sensor_error(offsets, errors, coverage, path):
    fig, (left, right) = plt.subplots(1, 2, figsize=(12, 4.2), layout="constrained")
    left.plot(offsets, errors, "o-", color="tab:blue")
    left.set(ylabel="median position error (mm)", ylim=(0, None))
    right.plot(offsets, coverage, "o-", color="tab:red")
    right.axhline(95, color="gray", linestyle="--", label="target")
    right.set(ylabel="true sources inside their 95 % ellipse (%)", ylim=(0, 100))
    right.legend()
    for ax in (left, right):
        ax.set_xlabel("error on each sensor coordinate, standard deviation (mm)")
        ax.grid(alpha=0.3)
    fig.suptitle(TITLE)
    fig.savefig(path, dpi=130)
    plt.close(fig)


def plot_picking(path):
    """Picking error of both methods on simulated bursts whose start is known. Return the errors (µs)."""
    _, waves = simulate_bursts()
    picks = {"fixed threshold": threshold_onset, "AIC": aic_onset}
    errors = {name: np.array([pick(w) for w in waves]) - START for name, pick in picks.items()}
    weak = int(np.nanargmax(errors["fixed threshold"]))  # the burst the threshold dates the latest
    fig, (left, right) = plt.subplots(1, 2, figsize=(13, 4.4), layout="constrained")
    left.plot(np.arange(len(waves[weak])) - START, waves[weak], color="gray", lw=0.8)
    for name, color in (("fixed threshold", "tab:red"), ("AIC", "tab:blue")):
        left.axvline(errors[name][weak], color=color, label=name)
        right.hist(np.clip(errors[name], -20, 60), np.arange(-20, 62, 2), alpha=0.6, color=color,
                   label=f"{name}: median {np.nanmedian(errors[name]):.0f} µs")
    left.set(xlim=(-100, 200), xlabel="time after the true start (µs)", ylabel="signal (V)", title="a weak burst")
    right.set(xlabel="picking error (µs), clipped to -20 and 60", ylabel="number of bursts", title=f"{len(waves)} simulated bursts")
    left.legend()
    right.legend()
    fig.suptitle(TITLE)
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return errors
