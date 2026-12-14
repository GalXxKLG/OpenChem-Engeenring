import math

import pytest

from openchem.calculos import (
    R, calor_sensible, concentracion_batch_primer_orden, convertir,
    conversion_cstr_primer_orden, conversion_pfr_primer_orden,
    factor_friccion_darcy, gas_ideal, perdida_presion_darcy, reynolds,
)


def test_gas_ideal():
    assert gas_ideal(101325, R * 300 / 101325, 300) == pytest.approx(1)


def test_reynolds():
    assert reynolds(1000, 1, 0.05, 0.001) == pytest.approx(50000)


def test_factor_laminar():
    assert factor_friccion_darcy(1000) == pytest.approx(0.064)


def test_transicion():
    with pytest.raises(ValueError):
        factor_friccion_darcy(3000)


def test_caida_presion():
    assert perdida_presion_darcy(0.02, 10, 0.1, 1000, 2) == pytest.approx(4000)


def test_calor_sensible():
    assert calor_sensible(2, 4180, 20, 30) == pytest.approx(83600)


def test_reactores():
    assert concentracion_batch_primer_orden(1, 0, 10) == 1
    assert conversion_cstr_primer_orden(1, 1) == pytest.approx(.5)
    assert conversion_pfr_primer_orden(1, 1) == pytest.approx(1 - math.exp(-1))


def test_temperatura():
    assert convertir(0, "°C", "K", "Temperatura") == pytest.approx(273.15)
    assert convertir(32, "°F", "°C", "Temperatura") == pytest.approx(0)
    with pytest.raises(ValueError):
        convertir(-300, "°C", "K", "Temperatura")


def test_conversiones():
    assert convertir(1, "atm", "Pa", "Presión") == pytest.approx(101325)
    assert convertir(1, "m³/h", "L/min", "Caudal") == pytest.approx(1000 / 60)


def test_invalidos():
    with pytest.raises(ValueError):
        gas_ideal(0, 1, 300)
    with pytest.raises(ValueError):
        reynolds(1000, -2, .1, .001)
    with pytest.raises(ValueError):
        convertir(1, "xyz", "Pa", "Presión")
