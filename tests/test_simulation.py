import numpy as np
import pytest

from heat_sim.config import SimulationConfig, InitialCondition, BoundaryConditions
from heat_sim.simulation import run_heat_simulation, initial_condition_array


def make_cfg(**overrides):
    base = dict(
        x_min=0.0,
        x_max=1.0,
        nx=11,
        t_max=0.1,
        dt=0.001,
        alpha=1.0,
        initial_condition=InitialCondition(type="uniform", amplitude=1.0),
        boundary_conditions=BoundaryConditions(left=0.0, right=0.0),
        output_file="dummy.csv",
        save_every=1,
    )
    base.update(overrides)
    return SimulationConfig(**base)


def test_initial_condition_uniform():
    cfg = make_cfg(initial_condition=InitialCondition(type="uniform", amplitude=3.0))
    x = np.linspace(cfg.x_min, cfg.x_max, cfg.nx)
    u0 = initial_condition_array(cfg, x)
    assert np.allclose(u0, 3.0)


def test_simulation_shape():
    cfg = make_cfg()
    sol = run_heat_simulation(cfg)
    assert sol.u.shape == (len(sol.t), len(sol.x))


def test_stability_error():
    # deliberately choose dt too large to violate stability
    cfg = make_cfg(dt=0.1)
    with pytest.raises(ValueError):
        run_heat_simulation(cfg)