"""Cálculos básicos de ingeniería química expresados en unidades SI."""

import math

R = 8.31446261815324  # J/(mol·K)


def gas_ideal(presion_pa: float, volumen_m3: float, temperatura_k: float) -> float:
    """Cantidad de sustancia en mol a partir de P, V y T."""
    if presion_pa <= 0 or volumen_m3 <= 0 or temperatura_k <= 0:
        raise ValueError("Presión, volumen y temperatura deben ser mayores que cero.")
    return presion_pa * volumen_m3 / (R * temperatura_k)


def reynolds(densidad: float, velocidad: float, diametro_m: float, viscosidad_pa_s: float) -> float:
    """Reynolds de un fluido en una tubería circular."""
    if densidad <= 0 or diametro_m <= 0 or viscosidad_pa_s <= 0 or velocidad < 0:
        raise ValueError("Densidad, diámetro y viscosidad > 0; velocidad >= 0.")
    return densidad * velocidad * diametro_m / viscosidad_pa_s


def factor_friccion_darcy(re: float, rugosidad_relativa: float = 0.0) -> float:
    """Laminar: 64/Re; turbulento: aproximación Swamee-Jain."""
    if re <= 0 or rugosidad_relativa < 0:
        raise ValueError("Re debe ser positivo y la rugosidad no negativa.")
    if re < 2300:
        return 64 / re
    if re < 4000:
        raise ValueError("Régimen transicional: no se estima el factor Darcy.")
    return 0.25 / math.log10(rugosidad_relativa / 3.7 + 5.74 / re**0.9)**2


def perdida_presion_darcy(factor: float, longitud_m: float, diametro_m: float,
                           densidad: float, velocidad: float) -> float:
    """Caída de presión Darcy-Weisbach en Pa, sin pérdidas menores."""
    if factor < 0 or longitud_m < 0 or velocidad < 0 or diametro_m <= 0 or densidad <= 0:
        raise ValueError("Parámetros físicos inválidos.")
    return factor * longitud_m / diametro_m * densidad * velocidad**2 / 2


def calor_sensible(masa_kg: float, cp_j_kg_k: float, t_inicial_c: float, t_final_c: float) -> float:
    """Q en joules, asumiendo Cp constante y ningún cambio de fase."""
    if masa_kg < 0 or cp_j_kg_k <= 0:
        raise ValueError("La masa debe ser no negativa y Cp positivo.")
    return masa_kg * cp_j_kg_k * (t_final_c - t_inicial_c)


def concentracion_batch_primer_orden(c0: float, k_s_1: float, tiempo_s: float) -> float:
    """Reactor batch ideal, A -> productos, irreversible y de orden 1."""
    if min(c0, k_s_1, tiempo_s) < 0:
        raise ValueError("Concentración, k y tiempo deben ser no negativos.")
    return c0 * math.exp(-k_s_1 * tiempo_s)


def conversion_cstr_primer_orden(k_s_1: float, tiempo_residencia_s: float) -> float:
    """Conversión en CSTR ideal isotérmico, volumen constante."""
    if min(k_s_1, tiempo_residencia_s) < 0:
        raise ValueError("k y tiempo deben ser no negativos.")
    kt = k_s_1 * tiempo_residencia_s
    return kt / (1 + kt)


def conversion_pfr_primer_orden(k_s_1: float, tiempo_residencia_s: float) -> float:
    """Conversión en PFR ideal isotérmico, volumen constante."""
    if min(k_s_1, tiempo_residencia_s) < 0:
        raise ValueError("k y tiempo deben ser no negativos.")
    return -math.expm1(-k_s_1 * tiempo_residencia_s)


def convertir(valor: float, origen: str, destino: str, magnitud: str) -> float:
    """Conversión de unidades de presión, energía, caudal y temperatura."""
    factores = {
        "Presión": {"Pa": 1.0, "kPa": 1000.0, "bar": 100000.0, "atm": 101325.0, "psi": 6894.757293168},
        "Energía": {"J": 1.0, "kJ": 1000.0, "cal": 4.184, "kcal": 4184.0},
        "Caudal": {"m³/s": 1.0, "m³/h": 1 / 3600, "L/s": 0.001, "L/min": 0.001 / 60},
    }
    if magnitud == "Temperatura":
        if origen not in ("°C", "K", "°F") or destino not in ("°C", "K", "°F"):
            raise ValueError("Unidad de temperatura desconocida.")
        kelvin = {
            "°C": lambda x: x + 273.15,
            "K": lambda x: x,
            "°F": lambda x: (x - 32) * 5 / 9 + 273.15,
        }[origen](valor)
        if kelvin < 0:
            raise ValueError("La temperatura no puede ser menor de cero Kelvin.")
        return {
            "°C": lambda x: x - 273.15,
            "K": lambda x: x,
            "°F": lambda x: (x - 273.15) * 9 / 5 + 32,
        }[destino](kelvin)
    if magnitud not in factores or origen not in factores[magnitud] or destino not in factores[magnitud]:
        raise ValueError("Magnitud o unidad desconocida.")
    return valor * factores[magnitud][origen] / factores[magnitud][destino]
