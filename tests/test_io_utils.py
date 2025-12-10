import numpy as np

from heat_sim.io_utils import save_solution_to_csv


def test_save_solution_to_csv(tmp_path):
    x = np.linspace(0, 1, 5)
    t = np.linspace(0, 0.1, 3)
    u = np.random.rand(3, 5)

    out_file = tmp_path / "solution.csv"
    save_solution_to_csv(x, t, u, str(out_file), save_every=1)

    content = out_file.read_text(encoding="utf-8").strip().splitlines()
    # header + 3 lines
    assert len(content) == 4
    assert content[0].startswith("t,x=")