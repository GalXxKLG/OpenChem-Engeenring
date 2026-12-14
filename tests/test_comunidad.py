from pathlib import Path
from streamlit.testing.v1 import AppTest
from openchem.comunidad import EJERCICIOS

def test_academy():
    app=AppTest.from_file(Path(__file__).resolve().parents[1]/"app.py",default_timeout=30).run()
    app.sidebar.selectbox[0].select("Academy y comunidad").run()
    assert not app.exception
    assert len(EJERCICIOS)==8
    assert len(app.tabs)==3

def test_nucleo():
    from openchem.calculos import gas_ideal
    from openchem.ingenieria import mezcla
    assert gas_ideal(101325,.024,298.15)>0
    assert mezcla(100,.2,50,.8)==(150,.4)
