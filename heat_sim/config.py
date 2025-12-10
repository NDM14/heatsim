import pathlib
from dataclasses import dataclass
from typing import Literal, Any, Dict

import yaml


ICType = Literal["sin", "uniform"]


@dataclass
class InitialCondition:
    type: ICType
    amplitude: float


@dataclass
class BoundaryConditions:
    left: float
    right: float


@dataclass
class SimulationConfig:
    x_min: float
    x_max: float
    nx: int
    t_max: float
    dt: float
    alpha: float
    initial_condition: InitialCondition
    boundary_conditions: BoundaryConditions
    output_file: str
    save_every: int


def load_config(path: str | pathlib.Path) -> SimulationConfig:
    """Load simulation configuration from a YAML file."""
    path = pathlib.Path(path)
    with path.open("r", encoding="utf-8") as f:
        data: Dict[str, Any] = yaml.safe_load(f)

    ic_data = data["initial_condition"]
    bc_data = data["boundary_conditions"]

    return SimulationConfig(
        x_min=float(data["x_min"]),
        x_max=float(data["x_max"]),
        nx=int(data["nx"]),
        t_max=float(data["t_max"]),
        dt=float(data["dt"]),
        alpha=float(data["alpha"]),
        initial_condition=InitialCondition(
            type=ic_data["type"],
            amplitude=float(ic_data["amplitude"]),
        ),
        boundary_conditions=BoundaryConditions(
            left=float(bc_data["left"]),
            right=float(bc_data["right"]),
        ),
        output_file=str(data["output_file"]),
        save_every=int(data["save_every"]),
    )