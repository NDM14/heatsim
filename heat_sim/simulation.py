from __future__ import annotations

from dataclasses import dataclass
import numpy as np

from .config import SimulationConfig


@dataclass
class HeatSolution:
    x: np.ndarray
    t: np.ndarray
    u: np.ndarray  # shape (nt, nx)


def initial_condition_array(cfg: SimulationConfig, x: np.ndarray) -> np.ndarray:
    """Generate initial condition u(x, t=0) based on config."""
    if cfg.initial_condition.type == "sin":
        # Example: u(x,0) = A * sin(pi * x / (x_max - x_min))
        L = cfg.x_max - cfg.x_min
        return cfg.initial_condition.amplitude * np.sin(np.pi * (x - cfg.x_min) / L)
    elif cfg.initial_condition.type == "uniform":
        return np.full_like(x, cfg.initial_condition.amplitude, dtype=float)
    else:
        raise ValueError(f"Unknown initial condition type: {cfg.initial_condition.type}")


def run_heat_simulation(cfg: SimulationConfig) -> HeatSolution:
    """
    Solve 1D heat equation u_t = alpha * u_xx using explicit finite differences.

    Stability condition (for explicit scheme): dt <= dx^2 / (2 * alpha).
    """
    x = np.linspace(cfg.x_min, cfg.x_max, cfg.nx)
    dx = x[1] - x[0]

    nt = int(cfg.t_max / cfg.dt) + 1
    t = np.linspace(0.0, cfg.t_max, nt)

    # stability check (not enforced, only warning)
    stability_limit = dx**2 / (2.0 * cfg.alpha)
    if cfg.dt > stability_limit:
        raise ValueError(
            f"Time step dt={cfg.dt} exceeds stability limit {stability_limit:.3e} "
            "for explicit scheme."
        )

    u = np.zeros((nt, cfg.nx), dtype=float)
    u[0, :] = initial_condition_array(cfg, x)

    # apply boundary conditions at t=0
    u[0, 0] = cfg.boundary_conditions.left
    u[0, -1] = cfg.boundary_conditions.right

    r = cfg.alpha * cfg.dt / dx**2  # diffusion number

    for n in range(0, nt - 1):
        # copy current timestep
        u_n = u[n, :].copy()
        # interior update i = 1..nx-2
        u[n + 1, 1:-1] = (
            u_n[1:-1] + r * (u_n[2:] - 2.0 * u_n[1:-1] + u_n[:-2])
        )

        # boundary conditions (Dirichlet)
        u[n + 1, 0] = cfg.boundary_conditions.left
        u[n + 1, -1] = cfg.boundary_conditions.right

    return HeatSolution(x=x, t=t, u=u)