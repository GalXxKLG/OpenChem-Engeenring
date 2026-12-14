"""Modelos educativos de ingeniería química. Unidades según cada función."""
from math import exp, expm1, isfinite, log, log1p, prod, fsum


def _validar(*valores):
    if not all(isfinite(v) for v in valores):
        raise ValueError("Todos los valores deben ser finitos.")


def mezcla(f1, x1, f2, x2):
    """Caudales másicos kg/h, fracciones másicas. Sin reacción."""
    _validar(f1, x1, f2, x2)
    if min(f1, f2) < 0 or f1 + f2 <= 0 or not (0 <= x1 <= 1 and 0 <= x2 <= 1):
        raise ValueError("Caudales no negativos, suma positiva y fracciones entre 0 y 1.")
    return f1 + f2, (f1*x1 + f2*x2)/(f1+f2)


def energia_mezcla(f1, cp1, t1, f2, cp2, t2):
    """Mezcla adiabática, sin reacción, Cp constantes y sin cambio de fase."""
    _validar(f1, cp1, t1, f2, cp2, t2)
    if min(f1, f2) < 0 or f1+f2 <= 0 or min(cp1, cp2) <= 0 or min(t1,t2) < -273.15:
        raise ValueError("Comprueba los caudales, Cp y temperaturas.")
    return (f1*cp1*t1+f2*cp2*t2)/(f1*cp1+f2*cp2)


def ergun(mu, rho, v, dp, eps, longitud):
    """Caída de presión en lecho fijo, Pa; velocidad superficial."""
    _validar(mu,rho,v,dp,eps,longitud)
    if min(mu,rho,dp) <= 0 or min(v,longitud) < 0 or not 0 < eps < 1:
        raise ValueError("Propiedades y diámetro positivos; porosidad entre 0 y 1.")
    viscoso = 150*mu*(1-eps)**2*v/(dp**2*eps**3)
    inercial = 1.75*rho*(1-eps)*v**2/(dp*eps**3)
    return viscoso*longitud, inercial*longitud


def conduccion(k1, e1, k2, e2, area, t1, t2):
    """Conducción estacionaria a través de dos placas, W."""
    _validar(k1,e1,k2,e2,area,t1,t2)
    if min(k1,k2,area) <= 0 or min(e1,e2) < 0 or e1+e2 <= 0:
        raise ValueError("Conductividades y área positivas; espesor total positivo.")
    resistencia = e1/(k1*area)+e2/(k2*area)
    return (t1-t2)/resistencia, resistencia


def intercambiador(u, area, th_in, th_out, tc_in, tc_out, contracorriente=True):
    """DTML y calor estimado, W; temperaturas terminales conocidas."""
    _validar(u,area,th_in,th_out,tc_in,tc_out)
    if min(u,area) <= 0 or th_in < th_out or tc_out < tc_in:
        raise ValueError("U y área positivos; el fluido caliente debe enfriarse y el frío calentarse.")
    a,b = (th_in-tc_out, th_out-tc_in) if contracorriente else (th_in-tc_in, th_out-tc_out)
    if min(a,b) <= 0:
        raise ValueError("Las diferencias terminales de temperatura deben ser positivas.")
    delta = (a+b)/2 if abs(a-b) <= 1e-9*max(a,b) else (a-b)/log1p((a-b)/b)
    return delta, u*area*delta


def batch_segundo(c0,k,t):
    """-rA=k CA²; k en L/(mol s), t en s."""
    _validar(c0,k,t)
    if min(c0,k,t) < 0:
        raise ValueError("Concentración, k y tiempo no negativos.")
    return c0/(1+k*c0*t)


def batch_reversible(a0,b0,k1,k2,t):
    """A ⇌ B, primer orden en ambas direcciones, volumen constante."""
    _validar(a0,b0,k1,k2,t)
    if min(a0,b0,k1,k2,t) < 0:
        raise ValueError("Todos los valores deben ser no negativos.")
    total=a0+b0
    if k1+k2 == 0:
        return a0,b0
    aeq=total*k2/(k1+k2)
    a=aeq+(a0-aeq)*exp(-(k1+k2)*t)
    return a,total-a


def raoult(x,p1,p2):
    """Presión de burbuja ideal y fracción molar del vapor, mismas unidades de presión."""
    _validar(x,p1,p2)
    if not 0 <= x <= 1 or min(p1,p2) <= 0:
        raise ValueError("Fracción molar entre 0 y 1; presiones positivas.")
    p=x*p1+(1-x)*p2
    return p,x*p1/p


def margules(x,a,p1,p2):
    """Margules de un parámetro A adimensional, vapor ideal."""
    _validar(x,a,p1,p2)
    if not 0 <= x <= 1 or min(p1,p2) <= 0 or abs(a)>20:
        raise ValueError("Fracción molar entre 0 y 1, presiones positivas, |A| ≤ 20.")
    g1,g2=exp(a*(1-x)**2),exp(a*x*x)
    p=x*g1*p1+(1-x)*g2*p2
    return g1,g2,p,x*g1*p1/p


def flash_binario(z,k1,k2):
    """Rachford-Rice, K constantes positivos. Retorna vapor, x1, y1; fase ausente = None."""
    _validar(z,k1,k2)
    if not 0 <= z <= 1 or min(k1,k2) <= 0:
        raise ValueError("z entre 0 y 1; valores K positivos.")
    if k1 == k2 == 1:
        raise ValueError("K1=K2=1: la fracción vaporizada es indeterminada.")
    def f(v):
        return z*(k1-1)/(1+v*(k1-1))+(1-z)*(k2-1)/(1+v*(k2-1))
    if f(0)<=0:
        return 0.0,z,None
    if f(1)>=0:
        return 1.0,None,z
    lo,hi=0.,1.
    for _ in range(80):
        v=(lo+hi)/2
        if f(v)>0:
            lo=v
        else:
            hi=v
    v=(lo+hi)/2
    x=z/(1+v*(k1-1))
    return v,x,k1*x


def fick(d,area,longitud,c1,c2):
    """Difusión estacionaria 1D, D m²/s, concentración mol/m³."""
    _validar(d,area,longitud,c1,c2)
    if min(d,area,longitud)<=0 or min(c1,c2)<0:
        raise ValueError("D, área y espesor positivos; concentraciones no negativas.")
    return d*(c1-c2)/longitud, d*area*(c1-c2)/longitud


def tanque_primer_orden(h0,delta_h,tau,t):
    """Respuesta a escalón del modelo lineal de nivel de primer orden."""
    _validar(h0,delta_h,tau,t)
    if tau<=0 or t<0 or min(h0,h0+delta_h)<0:
        raise ValueError("Tau positiva, tiempo no negativo y niveles físicos.")
    return h0-delta_h*expm1(-t/tau)


def _puntos(xs,ys):
    if len(xs)!=len(ys) or len(xs)<2 or len(xs)>50:
        raise ValueError("Introduce entre 2 y 50 pares de datos.")
    _validar(*xs,*ys)
    if len(set(xs))!=len(xs):
        raise ValueError("Los valores x no pueden repetirse.")


def lagrange(xs,ys,x):
    _puntos(xs,ys)
    _validar(x)
    return fsum(y*prod((x-xj)/(xi-xj) for j,xj in enumerate(xs) if j!=i)
                for i,(xi,y) in enumerate(zip(xs,ys)))


def newton(xs,ys,x):
    _puntos(xs,ys)
    _validar(x)
    c=list(ys)
    for j in range(1,len(xs)):
        for i in range(len(xs)-1,j-1,-1):
            c[i]=(c[i]-c[i-1])/(xs[i]-xs[i-j])
    y=c[-1]
    for i in range(len(xs)-2,-1,-1):
        y=c[i]+(x-xs[i])*y
    return y


def regresion_lineal(xs,ys):
    _puntos(xs,ys)
    xm,ym=fsum(xs)/len(xs),fsum(ys)/len(ys)
    m=fsum((x-xm)*(y-ym) for x,y in zip(xs,ys))/fsum((x-xm)**2 for x in xs)
    b=ym-m*xm
    total=fsum((y-ym)**2 for y in ys)
    r2=1-fsum((y-(m*x+b))**2 for x,y in zip(xs,ys))/total if total else None
    return m,b,r2


def emisiones(energia,factor,produccion):
    """Estimación de emisiones eléctricas: kWh, kg CO2e/kWh, kg producto."""
    _validar(energia,factor,produccion)
    if min(energia,factor)<0 or produccion<=0:
        raise ValueError("Energía y factor no negativos; producción positiva.")
    return energia*factor,energia*factor/produccion
