from streamlit.testing.v1 import AppTest
from openchem.panel import GRUPOS

def test_todas_las_pantallas():
    app=AppTest.from_file("app.py",default_timeout=30).run()
    assert not app.exception
    for grupo in app.sidebar.selectbox[0].options:
        app.sidebar.selectbox[0].select(grupo).run()
        assert not app.exception
        for herramienta in app.sidebar.radio[0].options:
            app.sidebar.radio[0].set_value(herramienta).run()
            assert not app.exception, herramienta
            assert not app.error, herramienta
