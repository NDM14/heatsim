
 I acknowledge the use of RAI (https://rai.uni-stuttgart.de/) to implement the entirety of this code.

 Promts:
 1. hello Generate a simulation for solving a heat equation. take parameters from a configuration file and write results to an output file. Add documentation and tests with pytest.
# 1D Heat Equation Simulation

This package implements a simple explicit finite-difference solver for the 1D heat
equation:

\[
u_t = \alpha u_{xx}, \quad x \in [x_{\min}, x_{\max}], \ t \in [0, t_{\max}].
\]

## Usage

1. Adjust `config.yaml`.
2. Run:


```bash
python main.py
