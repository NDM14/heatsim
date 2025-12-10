from __future__ import annotations

import numpy as np


def save_solution_to_csv(
    x: np.ndarray,
    t: np.ndarray,
    u: np.ndarray,
    output_file: str,
    save_every: int = 1,
) -> None:
    """
    Save the solution to a CSV file.

    Format: first row is header.
    Columns: t, x_0, x_1, ..., x_{nx-1}
    Only every 'save_every'-th time step is written.
    """
    if save_every <= 0:
        raise ValueError("save_every must be >= 1")

    x = np.asarray(x)
    t = np.asarray(t)
    u = np.asarray(u)

    if u.shape != (len(t), len(x)):
        raise ValueError("Shape mismatch: u must be (nt, nx)")

    header = "t," + ",".join(f"x={xi:.6g}" for xi in x)

    rows = []
    for i in range(0, len(t), save_every):
        row = [t[i], *u[i, :]]
        rows.append(row)

    data = np.array(rows)
    np.savetxt(output_file, data, delimiter=",", header=header, comments="")