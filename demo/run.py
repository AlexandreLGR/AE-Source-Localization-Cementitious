"""2D DEMO of the pipeline. Run from the repository root: python -m demo.run"""
from pathlib import Path

import numpy as np

from src.data_loading import simulate_hits
from src.hit_grouping import group_hits
from src.ae_analysis import plot_analysis
from src.plots import animate_localization, plot_classes, plot_error_vs_noise, plot_localization
from src.quality_score import quality_class, quality_score
from src.tdoa_solver import locate


def run(noise, n_events=20):
    sources, hits = simulate_hits(n_events, noise)
    events = group_hits(hits)
    assert len(events) == len(sources), "grouping lost or split an event"
    found = np.array([locate(times) for times in events])
    scores = [quality_score(xy, times) for xy, times in zip(found, events)]
    return sources, found, scores, np.linalg.norm(found - sources, axis=1)


def main():
    assert run(noise=0)[3].max() < 0.1  # self-check: exact without noise
    sources, found, scores, error = run(noise=0.5)
    folder = Path(__file__).parent
    plot_localization(sources, found, scores, folder / "demo_2d.png")
    animate_localization(sources, found, scores, folder / "demo_2d.gif")
    plot_classes(sources, found, scores, folder / "demo_2d_classes.png")
    plot_analysis(folder / "demo_2d_ae_analysis.png")
    levels = [0.1, 0.25, 0.5, 1, 2, 4]  # µs
    errors = [10 * run(level, n_events=300)[3] for level in levels]  # mm
    plot_error_vs_noise(levels, [np.median(e) for e in errors], [np.percentile(e, 95) for e in errors],
                        folder / "demo_2d_noise.png")
    print("2D DEMO - simulated data")
    classes = [quality_class(s) for s in scores]
    print("Classes:", {c: classes.count(c) for c in "ABC"})
    print(f"Mean error: {10 * error.mean():.1f} mm (max {10 * error.max():.1f} mm)")


if __name__ == "__main__":
    main()
