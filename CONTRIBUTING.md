# Contribuir a OpenChem / Contributing

¡Bienvenido! No necesitas saber programar para colaborar. Buscamos correcciones, ejemplos originales, casos de validación y modelos reproducibles. Welcome! Documentation, original exercises, validation cases and code are all useful.

## Primer aporte / First contribution

1. Consulta [tareas abiertas](https://github.com/GalXxKLG/OpenChem-Engeenring/issues) y comenta si quieres trabajar en una.
2. Haz un fork. Crea una rama con un nombre descriptivo.
3. Realiza una mejora pequeña pero sustantiva. Para un ejercicio, utiliza [esta plantilla](docs/plantilla-ejercicio.md).
4. Si cambias cálculos, agrega pruebas con resultados esperados obtenidos de manera independiente. Si corriges teoría, indica una fuente verificable y sus supuestos.
5. Ejecuta `python -m pip install -r requirements-dev.txt` y `python -m pytest -q` si modificas código.
6. Abre un pull request hacia main. Explica qué cambió, cómo lo verificaste y qué limitaciones existen.

English: choose an issue, fork the repository, create a descriptive branch, make a substantive change, add independent checks, run the tests and open a pull request. You may write in Spanish or English.

## Criterios de revisión / Review standards

- No inventes mediciones, fuentes, usuarios o resultados. Los ejemplos sintéticos deben estar etiquetados.
- No subas datos personales ni material de cursos que no tengas derecho a redistribuir.
- Respeta unidades, hipótesis y dominio de validez; no uses código educativo como garantía de seguridad industrial.
- La calidad importa más que el número de PR. No se aceptan aportes vacíos, duplicados o divididos artificialmente para aumentar métricas.
- Las aportaciones se publican bajo MIT. Indica el uso de herramientas de IA cuando sea relevante y revisa personalmente las matemáticas.

See [Code of Conduct](CODE_OF_CONDUCT.md) and [security policy](SECURITY.md).
