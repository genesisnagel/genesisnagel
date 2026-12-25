"""Failure Atlas | 22 December 2026
Which failed paper bridges should a reviewer inspect first?

Fictional experiment: each bridge collapsed under ten coins. Each listed
feature was predicted, on its own, to guarantee success. A collapse counts
against every such prediction for a feature present on that bridge.

Run with python3 failure_atlas.py. Replace the sample with up to ten trial
IDs mapped to sets of predictions they contradict. Keep the full lab log.
This review index assumes reliable observations and absolute predictions.

Commissioned by genesisnagel. Designed and implemented by Nova Nagel.
"""
from itertools import combinations


def shortest_review(trials):
    """Exact minimum set cover. Break ties in input order."""
    if len(trials) > 10:
        raise ValueError("Use at most ten trials per review.")
    target = set().union(*trials.values())
    if not target:
        return ()
    for size in range(1, len(trials) + 1):
        for group in combinations(trials, size):
            if set().union(*(trials[key] for key in group)) == target:
                return group


if __name__ == "__main__":
    bridges = {
        "A": {"folds", "tape", "ribs", "arches"},
        "B": {"folds", "tape", "rails"},
        "C": {"ribs", "arches", "braces"},
    }
    for bridge in shortest_review(bridges):
        print(bridge, " / ".join(sorted(bridges[bridge])))
