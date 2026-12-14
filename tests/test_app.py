from streamlit.testing.v1 import AppTest
from pathlib import Path

def test_todas_las_pantallas():
    app=AppTest.from_file(Path(__file__).resolve().parents[1] / "app.py",default_timeout=30).run()
    assert not app.exception
    for grupo in app.sidebar.selectbox[0].options:
        if grupo=="Inicio":
            continue
        app.sidebar.selectbox[0].select(grupo).run()
        assert not app.exception
        for herramienta in app.sidebar.radio[0].options:
            app.sidebar.radio[0].set_value(herramienta).run()
            assert not app.exception, herramienta
            assert not app.error, herramienta
