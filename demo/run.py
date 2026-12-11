"""2D DEMO of the pipeline. Run from the repository root: python -m demo.run"""
from pathlib import Path

import numpy as np

from src.data_loading import simulate_hits
from src.hit_grouping import group_hits
from src.plots import animate_localization, plot_localization
from src.quality_score import quality_score
from src.tdoa_solver import locate


def run(noise):
    sources, hits = simulate_hits(noise=noise)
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
    print("2D DEMO - simulated data")
    print(f"Mean error: {10 * error.mean():.1f} mm (max {10 * error.max():.1f} mm)")


if __name__ == "__main__":
    main()
