"""Run definitions."""

from missions import t2_ExpoSed, t3_drone

RUNS = {
    "A": {"function": t2_ExpoSed, "needs_init": True},
    "b": {"function": t3_drone, "needs_init": False},
}

RUN_KEYS = ["A", "b"]
