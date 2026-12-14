import math
import pytest
from openchem import avanzados as a

def test_bomba():
    assert a.bomba(.01,1000,10,.5)==pytest.approx((980.665,1961.33))
def test_fluidizacion():
    ar,re,u=a.fluidizacion(.001,2500,1000,.001)
    assert ar==pytest.approx(14709.975)
    assert re**2+67.4*re==pytest.approx(.0408*ar)
    assert u==pytest.approx(re*.001/(1000*.001))
def test_ntu():
    n,e,q,th,tc=a.ntu(100,10,1000,1000,100,0)
    assert (n,e,q,th,tc)==pytest.approx((1,.5,50000,50,50))
    _,_,q,th,tc=a.ntu(100,10,2000,1000,100,20)
    assert q==pytest.approx(2000*(100-th))
    assert q==pytest.approx(1000*(tc-20))
def test_arrhenius():
    assert a.arrhenius(.01,50,300,300)==pytest.approx((.01,))
    assert a.arrhenius(.01,50,300,350)[0]>.01
def test_reactores():
    assert a.volumen_reactores(1,1,.5)==pytest.approx((1,math.log(2)))
def test_fenske():
    assert a.fenske(2,.8,.2)==pytest.approx((4,))
def test_absorcion():
    assert a.absorcion(1,1,1,.1,3)==pytest.approx((1,.025,.75))
    assert a.absorcion(2,1,1,.1,2)==pytest.approx((2,.1/7,6/7))
def test_antoine():
    assert a.antoine(8.07131,1730.63,233.426,100)[1]==pytest.approx(101.325,rel=.003)
def test_vdw():
    p,z=a.van_der_waals(300,.02,0,0)
    assert p==pytest.approx(8.314462618*300/.02)
    assert z==pytest.approx(1)
def test_titulacion():
    assert a.titulacion_acido(.1,25,.1,25)==pytest.approx((7,25))
    assert a.titulacion_acido(.1,25,.1,0)[0]==pytest.approx(1)
    assert a.titulacion_acido(.1,25,.1,75)[0]==pytest.approx(12.69897)
def test_vpn():
    assert a.vpn(100,60,0,2)==pytest.approx((20,))
def test_incertidumbre():
    assert a.incertidumbre_producto(2,.1,3,.2)==pytest.approx((6,.5))
def test_trapecio():
    assert a.trapecio([0,1,2],[0,2,4])==pytest.approx(4)
def test_pid():
    p=a.pid(1,0,0,1,1,.1,10)
    assert p[0]==(0,1,0,1)
    assert p[-1][2]==pytest.approx(.5,abs=.001)
@pytest.mark.parametrize("fn,args",[
    (a.bomba,(1,1000,10,0)),(a.fluidizacion,(.01,1000,1000,.001)),
    (a.ntu,(100,10,0,10,100,0)),(a.fenske,(1,.8,.2)),
    (a.absorcion,(1,1,1,.1,2.5)),(a.van_der_waals,(300,.001,1,.002)),
    (a.titulacion_acido,(0,25,.1,25)),(a.vpn,(100,10,-1,3)),
    (a.trapecio,([2,1],[1,2])),(a.pid,(1,1,1,1,1,1,10))
])
def test_invalidos(fn,args):
    with pytest.raises(ValueError):
        fn(*args)
