from streamlit.testing.v1 import AppTest
from pathlib import Path

def test_todas_las_pantallas():
    app=AppTest.from_file(Path(__file__).resolve().parents[1] / "app.py",default_timeout=30).run()
    assert not app.exception
    for grupo in app.sidebar.selectbox[0].options:
        if grupo in ("Inicio","Academy y comunidad"):
            continue
        app.sidebar.selectbox[0].select(grupo).run()
        assert not app.exception
        for herramienta in app.sidebar.radio[0].options:
            app.sidebar.radio[0].set_value(herramienta).run()
            assert not app.exception, herramienta
            assert not app.error, herramienta


def test_busqueda_y_acceso():
    app=AppTest.from_file(Path(__file__).resolve().parents[1] / "app.py",default_timeout=30).run()
    app.text_input[0].set_value("Ergun").run()
    assert not app.exception
    botones=[b for b in app.button if "Ergun" in b.label]
    assert len(botones)==1
    botones[0].click().run()
    assert not app.exception
    assert not app.error
    assert app.sidebar.radio[0].value=="Lecho empacado (Ergun)"


def test_guardar_y_restablecer():
    app=AppTest.from_file(Path(__file__).resolve().parents[1] / "app.py",default_timeout=30).run()
    app.text_input[0].set_value("Balance de materia").run()
    [b for b in app.button if b.label=="Balance de materia"][0].click().run()
    assert not app.exception
    app.number_input(key="param_Balance de materia_0").set_value(200.).run()
    [b for b in app.button if b.label=="Restablecer ejemplo"][0].click().run()
    assert app.number_input(key="param_Balance de materia_0").value==100.
    app.button(key="favorito_actual").click().run()
    assert app.button(key="favorito_actual").label=="★ Guardado"
    app.button(key="regreso_inicio").click().run()
    assert app.sidebar.selectbox[0].value=="Inicio"
    assert not app.exception

def test_catalogo_didactico():
    from openchem.aprendizaje import GUIA
    from openchem.didactica import DETALLES
    assert set(GUIA)==set(DETALLES)
