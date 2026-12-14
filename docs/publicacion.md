# Publicación de la biblioteca

Nombre propuesto: **openchem-engineering**. Su disponibilidad en PyPI no se ha confirmado.

1. Crea una cuenta en https://pypi.org/account/register/ y configura 2FA. Comprueba disponibilidad del nombre.
2. En https://pypi.org/manage/account/publishing/ añade un Trusted Publisher pendiente para el proyecto: propietario GalXxKLG, repositorio OpenChem-Engeenring, workflow publish.yml, entorno pypi.
3. En GitHub Settings → Environments crea pypi y, si es posible, exige revisión antes de publicar.
4. Ejecuta localmente `python -m pip install build twine`, `python -m build`, `python -m twine check dist/*`. Verifica que la versión corresponda al release deseado.
5. En Actions → Publish package → Run workflow, selecciona main e introduce la versión exacta. La publicación usa OIDC, no requiere guardar un token de PyPI.
6. Verifica el proyecto en PyPI y prueba la instalación en un entorno limpio.

Hasta completar estos pasos, la instalación desde PyPI no está disponible de forma confirmada. No anuncies el comando de instalación desde PyPI como funcional antes de verificarlo.

Para activar la documentación web estática: GitHub Settings → Pages → Deploy from a branch → main → /docs. El sitio estático es bilingüe; los Markdown detallados enlazan a GitHub.
