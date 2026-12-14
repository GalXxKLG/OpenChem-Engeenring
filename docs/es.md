# Guía rápida en español

## Aplicación web

Abre el laboratorio y selecciona una materia. Introduce los parámetros con sus unidades. Consulta la lectura de ingeniería, las curvas de sensibilidad y los supuestos antes de interpretar los valores. Los ejemplos iniciales son ilustrativos.

## Biblioteca Python

Desde el repositorio descargado, instala con `python -m pip install .`. El núcleo no necesita Streamlit ni dependencias externas.

```python
from openchem.calculos import gas_ideal
from openchem.ingenieria import mezcla, raoult
from openchem.avanzados import volumen_reactores
print(gas_ideal(101325, 0.024, 298.15)) # mol
print(mezcla(100, .2, 50, .8)) # kg/h, fracción másica
print(raoult(.4, 80, 30)) # kPa, fracción molar vapor
print(volumen_reactores(1, .02, .8)) # L, L
```

Para el sitio local, instala `python -m pip install ".[web]"` y ejecuta `streamlit run app.py`.

## Módulos

| Módulo | Contenido |
|---|---|
| calculos | gases ideales, tuberías, calor y reactores |
| ingenieria | balances, Ergun, equilibrio, transporte y métodos numéricos |
| avanzados | bombas, NTU, Arrhenius, absorción, PID y más |
| operaciones | extracción, adsorción, convección, dilución y película |

Consulta las funciones y sus docstrings para las unidades exactas. No se asume una única unidad para todas las funciones. Los modelos no son software industrial certificado.

[Ejercicios resueltos](ejercicios.md) · [English](en.md)
