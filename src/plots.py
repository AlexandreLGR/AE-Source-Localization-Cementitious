"""2D DEMO: localization map and its animation."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter

from .data_loading import PLATE, SENSORS
from .quality_score import quality_class


def _plate():
    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.scatter(*SENSORS.T, marker="s", s=90, color="black", label="sensors", clip_on=False)
    ax.set(xlim=(0, PLATE[0]), ylim=(0, PLATE[1]), aspect="equal", xlabel="x (cm)", ylabel="y (cm)")
    ax.set_title("2D DEMO - simulated data, not research results")
    return fig, ax


def _points(fig, ax, sources, found, scores):
    truth = ax.scatter(*sources.T, s=110, facecolors="none", edgecolors="gray", label="true source")
    points = ax.scatter(*found.T, c=scores, cmap="viridis", vmin=0, vmax=max(scores), label="estimate")
    fig.colorbar(points, ax=ax, label="residual (µs, lower is better)", shrink=0.8)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3)
    return truth, points


def plot_localization(sources, found, scores, path):
    fig, ax = _plate()
    _points(fig, ax, sources, found, scores)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def animate_localization(sources, found, scores, path):
    """GIF: events appear one by one, then the full map is held for a moment."""
    fig, ax = _plate()
    truth, points = _points(fig, ax, sources, found, scores)
    fig.tight_layout()
    scores = np.asarray(scores)

    def frame(k):
        n = min(k + 1, len(sources))
        truth.set_offsets(sources[:n])
        points.set_offsets(found[:n])
        points.set_array(scores[:n])

    FuncAnimation(fig, frame, frames=len(sources) + 8).save(path, writer=PillowWriter(fps=4), dpi=90)
    plt.close(fig)


def plot_error_vs_noise(noise_levels, median, high, path):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(noise_levels, median, "o-", label="median")
    ax.plot(noise_levels, high, "s--", label="95th percentile")
    ax.set(xlabel="arrival-time noise, standard deviation (µs)", ylabel="position error (mm)")
    ax.set_title("2D DEMO - simulated data, not research results")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_classes(sources, found, scores, path):
    """Same map, colored by quality class instead of residual."""
    fig, ax = _plate()
    ax.scatter(*sources.T, s=110, facecolors="none", edgecolors="gray", label="true source")
    classes = np.array([quality_class(s) for s in scores])
    for name, color in (("A", "tab:green"), ("B", "tab:orange"), ("C", "tab:gray")):
        keep = classes == name
        ax.scatter(*found[keep].T, color=color, label=f"class {name} ({keep.sum()})")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=4)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
