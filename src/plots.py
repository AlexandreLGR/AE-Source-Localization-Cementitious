"""2D DEMO: localization map with uncertainty ellipses, its animation, and error versus noise."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Ellipse

from .data_loading import PLATE, SENSORS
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
