from heat_sim.config import load_config
from heat_sim.simulation import run_heat_simulation
from heat_sim.io_utils import save_solution_to_csv


def main(config_path: str = "config.yaml") -> None:
    """
    Entry point for running the heat equation simulation.

    Example:
        python main.py
    """
    cfg = load_config(config_path)
    solution = run_heat_simulation(cfg)
    save_solution_to_csv(
        x=solution.x,
        t=solution.t,
        u=solution.u,
        output_file=cfg.output_file,
        save_every=cfg.save_every,
    )


if __name__ == "__main__":
    main()