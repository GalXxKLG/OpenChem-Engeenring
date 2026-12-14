import math
import pytest
from openchem import ingenieria as e

def test_mezcla():
    assert e.mezcla(100,.2,50,.8)==pytest.approx((150,.4))

def test_energia():
    assert e.energia_mezcla(100,4.18,20,100,4.18,80)==pytest.approx(50)

def test_ergun():
    a,b=e.ergun(.001,1000,.02,.005,.4,1)
    assert a==pytest.approx(675)
    assert b==pytest.approx(1312.5)
    assert e.ergun(.001,1000,0,.005,.4,1)==(0,0)

def test_conduccion():
    assert e.conduccion(1,.1,1,.1,2,100,0)==pytest.approx((1000,.1))

def test_intercambiador():
    assert e.intercambiador(300,10,90,60,20,40)==pytest.approx((10/math.log(50/40),3000*10/math.log(50/40)))
    assert e.intercambiador(100,2,90,60,20,50)==pytest.approx((40,8000))

def test_batch_segundo():
    assert e.batch_segundo(1,.01,100)==pytest.approx(.5)

def test_batch_reversible():
    a,b=e.batch_reversible(1,0,.002,.0009,100000)
    assert a==pytest.approx(.0009/.0029)
    assert a+b==pytest.approx(1)
    assert e.batch_reversible(1,2,0,0,10)==(1,2)

def test_raoult():
    assert e.raoult(.4,80,30)==pytest.approx((50,.64))

def test_margules_ideal():
    assert e.margules(.4,0,80,30)==pytest.approx((1,1,50,.64))

def test_flash():
    v,x,y=e.flash_binario(.5,2,.5)
    assert (v,x,y)==pytest.approx((.5,1/3,2/3))
    assert (1-v)*x+v*y==pytest.approx(.5)
    assert e.flash_binario(.5,.5,.6)==(0,.5,None)
    assert e.flash_binario(.5,2,3)==(1,None,.5)

def test_fick():
    assert e.fick(1e-5,2,.01,5,1)==pytest.approx((.004,.008))

def test_tanque():
    assert e.tanque_primer_orden(1,.5,30,0)==1
    assert e.tanque_primer_orden(1,.5,30,30)==pytest.approx(1+.5*(1-math.exp(-1)))

def test_numericos():
    for fn in (e.newton,e.lagrange):
        assert fn([0,1,2],[0,1,4],1.5)==pytest.approx(2.25)
    assert e.regresion_lineal([0,1,2],[1,3,5])==pytest.approx((2,1,1))

def test_emisiones():
    assert e.emisiones(100,.4,50)==pytest.approx((40,.8))

@pytest.mark.parametrize("fn,args",[
    (e.mezcla,(0,.2,0,.4)),(e.ergun,(.001,1000,.02,.005,1,1)),
    (e.intercambiador,(100,1,50,30,20,60)),(e.flash_binario,(.5,1,1)),
    (e.newton,([1,1],[2,3],1)),(e.emisiones,(100,.4,0)),
    (e.batch_segundo,(1,-.1,10)),(e.raoult,(1.2,80,30)),
])
def test_validacion(fn,args):
    with pytest.raises(ValueError):
        fn(*args)
