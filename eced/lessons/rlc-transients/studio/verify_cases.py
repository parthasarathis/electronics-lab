"""Verify the shared Manim and Visualize reference traces against the RLC state equations."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp


def verify(case):
    params = case["circuit"]
    times = case["times"]

    def ode(_, state):
        voltage, current = state
        return [
            current / params["C"],
            (params["V"] - params["R"] * current - voltage) / params["L"],
        ]

    solution = solve_ivp(
        ode,
        (0, times[-1]),
        (params["v0"], params["i0"]),
        t_eval=times,
        rtol=1e-11,
        atol=1e-13,
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    reference = np.asarray(case["samples"])
    np.testing.assert_allclose(solution.y.T, reference, rtol=0, atol=1e-8)
    error = np.max(np.abs(solution.y.T - reference))
    print(f'{case["regime"]}: {len(times)} points, max difference {error:.3g}')


if __name__ == "__main__":
    path = Path(__file__).with_name("rlc-cases.json")
    for case in json.loads(path.read_text(encoding="utf-8")):
        verify(case)

