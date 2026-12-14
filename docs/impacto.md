# Medición transparente del impacto

No contamos sesiones web como usuarios únicos ni inventamos descargas. El sitio no incorpora rastreadores, cookies de analítica propias ni almacenamiento de datos personales de estudiantes.

## Evidencias disponibles

El script `scripts/impacto.py` obtiene datos públicos de GitHub: estrellas, forks y PR fusionadas en los últimos 365 días, incluyendo una cuenta de autores externos distintos (excluye al propietario y bots identificables). No demuestra que cada cuenta corresponda a una persona distinta. No cuenta las PR del propio mantenedor como externas.

```bash
python scripts/impacto.py
```

Se puede usar una variable de entorno GITHUB_TOKEN para límites de API mayores; nunca se imprime ni guarda el token. El informe es una instantánea JSON, no modifica el repositorio. La acción manual **Impact report** genera un artefacto descargable.

## Otras métricas

- GitHub Insights → Traffic: visitas y clones de los últimos 14 días; no equivale a uso de la app.
- PyPI: medir descargas solo después de publicar y usando datos verificables, aclarando que descargas no son usuarios.
- Streamlit: no tenemos una medición global de visitas. La app muestra únicamente actividad de la sesión actual; no se suma entre visitantes.
- Docentes y alumnos: recopilar voluntariamente opiniones con consentimiento; no publicar nombres sin permiso.
- Dependencias: verificar en registros o el grafo de dependencias cuando existan.

No subir datos personales, no fabricar cuentas, estrellas, descargas ni contribuciones. El objetivo es mejorar el proyecto y documentar su impacto real.
