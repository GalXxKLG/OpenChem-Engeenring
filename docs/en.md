# English quickstart

OpenChem Engineering is an MIT-licensed educational project with a Spanish-language web laboratory and a reusable Python core. It provides simplified chemical engineering calculations, plots and explanations. It is not certified process-design software.

## Install from source

Clone the repository, then run `python -m pip install .`. The core calculation modules have no external dependencies.

```python
from openchem.calculos import gas_ideal
from openchem.ingenieria import mezcla, raoult
from openchem.avanzados import volumen_reactores

print(gas_ideal(101325, 0.024, 298.15)) # mol
print(mezcla(100, .2, 50, .8)) # kg/h, mass fraction
print(raoult(.4, 80, 30)) # kPa, vapor mole fraction
print(volumen_reactores(1, .02, .8)) # CSTR and PFR volume, L
```

For local web use, install `python -m pip install ".[web]"` and run `streamlit run app.py`.

## Model modules

- `calculos`: ideal gas, pipe flow, sensible heat and first-order reactors.
- `ingenieria`: material and energy balances, packed beds, equilibrium and numerical methods.
- `avanzados`: pumps, heat exchangers, kinetics, absorption and PID.
- `operaciones`: extraction, adsorption, convection, dilution and film mass transfer.

Check each function's units and assumptions. The examples are illustrative, not experimental measurements. The interface itself is currently Spanish; contributions to translation are welcome.

[Contributing](../CONTRIBUTING.md) · [Spanish guide](es.md)
