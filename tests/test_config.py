### Tests with pytest

#### `tests/test_config.py`

import io
import textwrap

from heat_sim.config import load_config


def test_load_config(tmp_path):
    yaml_content = textwrap.dedent(
        """
        x_min: 0.0
        x_max: 1.0
        nx: 11
        t_max: 0.1
        dt: 0.01
        alpha: 1.0
        initial_condition:
          type: "uniform"
          amplitude: 2.0
        boundary_conditions:
          left: 0.0
          right: 1.0
        output_file: "out.csv"
        save_every: 2
        """
    )
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text(yaml_content, encoding="utf-8")

    cfg = load_config(cfg_file)
    assert cfg.nx == 11
    assert cfg.initial_condition.type == "uniform"
    assert cfg.initial_condition.amplitude == 2.0
    assert cfg.boundary_conditions.right == 1.0
    assert cfg.output_file == "out.csv"
    assert cfg.save_every == 2