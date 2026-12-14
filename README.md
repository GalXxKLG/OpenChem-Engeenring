# ⚗️ OpenChem Engineering

Proyecto de código abierto para estudiantes de ingeniería química. Incluye calculadoras educativas, documentación en español e interfaz web en Streamlit.

**Estado:** versión 0.6.0. No es software certificado para diseño industrial.

## Aplicación en línea

[**Abrir OpenChem Engineering**](https://openchem-engineering.streamlit.app/)

Acceso desde el navegador, sin instalar Python.

## Comunidad y biblioteca

[![Pruebas](https://github.com/GalXxKLG/OpenChem-Engeenring/actions/workflows/tests.yml/badge.svg)](https://github.com/GalXxKLG/OpenChem-Engeenring/actions/workflows/tests.yml)

[English README](README.en.md) · [Academy](docs/README.md) · [Contribuir](CONTRIBUTING.md) · [Ejercicios](docs/ejercicios.md) · [Impacto](docs/impacto.md)

La biblioteca Python se puede instalar desde el repositorio con `python -m pip install .`. La publicación en PyPI está preparada pero no confirmada; consulta [los pasos de publicación](docs/publicacion.md). La versión 0.6.0 agrega Academy y un centro de comunidad en la aplicación, ocho ejercicios originales y documentación bilingüe.

## Herramientas

- Ley de gases ideales: n = PV/(RT).
- Flujo en tuberías: Reynolds, factor Darcy y caída de presión (sin pérdidas menores).
- Calor sensible: Q = m Cp (Tf − Ti).
- Reactores ideales Batch, CSTR y PFR de primer orden.
- Conversión de unidades de presión, temperatura, energía y caudal.
- Gráficas de concentración en un reactor Batch con descarga CSV.

### Nuevos módulos en 0.2.0

| Materia | Herramientas |
|---|---|
| Balances | Mezclador de materia y mezcla adiabática |
| Fluidos | Ergun para lechos empacados |
| Calor | Conducción de dos capas e intercambiador DTML |
| Reactores | Batch de segundo orden y reversible A ⇌ B |
| Termodinámica y separación | Raoult, Margules y flash binario |
| Fenómenos de transporte | Difusión de Fick |
| Control | Respuesta de tanque de primer orden |
| Métodos numéricos | Newton, Lagrange y regresión lineal |
| Sustentabilidad | Estimación de emisiones eléctricas |

Las nuevas calculadoras muestran ecuaciones, supuestos, datos y resultados; permiten exportar CSV y Excel. No incluyen diseño mecánico, bases de datos termodinámicas ni validación experimental. Los factores de emisión son entradas del usuario, no valores oficiales.

### Versión 0.3.0

Nuevo catálogo navegable con búsqueda, diseño minimalista, resultados en tarjetas y 14 herramientas adicionales:

- Fluidos: potencia de bombeo y fluidización Wen–Yu.
- Calor: efectividad-NTU en contracorriente.
- Reactores: Arrhenius y dimensionamiento CSTR/PFR.
- Separación y termodinámica: Fenske, Kremser, Antoine y Van der Waals.
- Química analítica: titulación ácido/base fuerte y propagación de incertidumbre.
- Proyectos: valor presente neto.
- Métodos numéricos: integración por trapecios.
- Control: simulación PID de un proceso lineal de primer orden.

Los modelos son educativos y los ejemplos son datos ilustrativos, no resultados experimentales.

### Versión 0.4.0 — laboratorio didáctico

- Explicaciones desplegables, interpretación física y gráficos de sensibilidad interactivos.
- Curvas de reactores, comparación de conversiones, interpolación y residuos.
- Nuevas operaciones: balance con reacción, extracción líquido-líquido, adsorción de Langmuir, convección, dilución y transferencia por película.
- Descarga de curvas en CSV; cada barrido cambia una sola variable y omite estados inválidos.
- Las curvas son predicciones de modelos, no mediciones experimentales.

### Versión 0.5.0 — rediseño de producto

- Identidad de laboratorio con portada, diagrama de proceso, catálogo de tarjetas y navegación por materias.
- Búsqueda, favoritos y herramientas recientes durante la sesión.
- Calculadoras de fichas con panel de parámetros, ejemplo restablecible, métricas y pestañas de análisis, modelo y exportación.
- Contexto de aplicación y errores comunes para las 40 herramientas.
- Comparativas específicas de equilibrio, reactores, Ergun, titulación y efectividad-NTU.
- CSS adaptable; la aplicación conserva Streamlit y no necesita servicios adicionales.

## Referencias de estudio

- Felder, Rousseau y Bullard, *Elementary Principles of Chemical Processes*.
- Bird, Stewart y Lightfoot, *Transport Phenomena*.
- Fogler, *Elements of Chemical Reaction Engineering*.
- Smith, Van Ness, Abbott y Swihart, *Introduction to Chemical Engineering Thermodynamics*.
- Incropera et al., *Fundamentals of Heat and Mass Transfer*.
- Chapra y Canale, *Numerical Methods for Engineers*.

## Instalación

Requiere Python 3.10 o posterior.

```bash
git clone https://github.com/GalXxKLG/OpenChem-Engeenring.git
cd OpenChem-Engeenring
python -m venv .venv
```

Activa el entorno: Windows: `.venv\Scripts\activate`; macOS/Linux: `source .venv/bin/activate`.

```bash
pip install -r requirements.txt
streamlit run app.py
```

Abre en tu navegador el enlace local que muestre Streamlit (normalmente http://localhost:8501).

## Publicar en Streamlit Community Cloud

1. Inicia sesión en https://share.streamlit.io/ con GitHub.
2. Crea una aplicación a partir de este repositorio público.
3. Selecciona el repositorio `GalXxKLG/OpenChem-Engeenring`, rama `main` y archivo principal `app.py`.
4. Selecciona Python 3.11 si está disponible y despliega la aplicación.

Streamlit instala las dependencias de `requirements.txt`. No se requieren credenciales ni servicios externos para las calculadoras. La aplicación del proyecto está disponible en https://openchem-engineering.streamlit.app/.

## Pruebas

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

GitHub Actions ejecuta las pruebas automáticamente cuando hay cambios.

## Modelos y supuestos

Los cálculos usan unidades SI y modelos simplificados. La aproximación de Swamee-Jain se usa para régimen turbulento, y para 2300 ≤ Re < 4000 no se estima el factor Darcy. Los reactores consideran reacción irreversible de primer orden, condiciones isotérmicas y densidad constante.

**Importante:** valida cada resultado antes de utilizarlo para decisiones de seguridad, equipos o procesos industriales.

## Contribuciones

Para participar, abre un Issue con un error o una propuesta, o crea un Pull Request con mejoras y pruebas. Documenta los supuestos de cualquier ecuación nueva.

## Próximos pasos

Destilación McCabe–Thiele a reflujo finito, Peng–Robinson, regresión polinomial, balances con reacción y validación con casos publicados.

## Licencia

MIT. Consulta el archivo LICENSE.
