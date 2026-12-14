import pytest
from openchem import operaciones as o
from openchem.visualizacion import barrido
from openchem.aprendizaje import GUIA
from openchem.panel import MODELOS,NUMERICOS

def test_reaccion():
    assert o.reaccion(10,.5,2)==(5,12,17)
def test_extraccion():
    assert o.extraccion(2,1)==pytest.approx((2/3,1/3))
def test_langmuir():
    assert o.langmuir(100,.1,10)==pytest.approx((50,.5))
def test_conveccion():
    assert o.conveccion(10,2,80,20)==(1200,)
def test_dilucion():
    assert o.dilucion(1,10,100)==pytest.approx((.1,.01))
def test_pelicula():
    assert o.pelicula(.01,2,5,1)==pytest.approx((.04,.08))
def test_barrido():
    datos=barrido(o.dilucion,[1,10,100],2,0,0,100,11)
    assert datos[0]==(0,None)
    assert datos[1]==(10,1)
    assert datos[-1]==(100,.1)
    assert all(n in GUIA for n in MODELOS)
    assert all(n in GUIA for n in NUMERICOS)
@pytest.mark.parametrize("fn,args",[(o.reaccion,(10,1.1,2)),(o.extraccion,(-1,2)),(o.langmuir,(1,2,-1)),(o.conveccion,(0,2,20,30)),(o.dilucion,(1,100,10)),(o.pelicula,(0,1,2,3))])
def test_invalidos(fn,args):
    with pytest.raises(ValueError):
        fn(*args)
