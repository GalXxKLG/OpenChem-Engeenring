"""Modelos de ingeniería para docencia; no sustituyen diseño certificado."""
from math import exp, expm1, log, log10, sqrt, fsum
from openchem.ingenieria import _validar, _puntos

def bomba(q, rho, h, eta):
    """Caudal m³/s; altura m; eficiencia 0–1; potencia W."""
    _validar(q,rho,h,eta)
    if min(q,h)<0 or rho<=0 or not 0<eta<=1:
        raise ValueError("Caudal y altura no negativos; densidad positiva; eficiencia entre 0 y 1.")
    p=rho*9.80665*q*h
    return p,p/eta

def fluidizacion(dp,rhop,rho,mu):
    """Wen–Yu: diámetro m, densidades kg/m³, viscosidad Pa s."""
    _validar(dp,rhop,rho,mu)
    if min(dp,rho,mu)<=0 or rhop<=rho:
        raise ValueError("La partícula debe ser más densa que el fluido; propiedades positivas.")
    ar=9.80665*dp**3*rho*(rhop-rho)/mu**2
    re=0.0408*ar/(sqrt(33.7**2+0.0408*ar)+33.7)
    return ar,re,re*mu/(rho*dp)

def ntu(u,area,ch,cc,th,tc):
    """Contracorriente ideal, capacidades térmicas W/K, temperaturas °C."""
    _validar(u,area,ch,cc,th,tc)
    if min(u,area,ch,cc)<=0 or th<tc or tc<-273.15:
        raise ValueError("UA y capacidades positivas; entrada caliente no menor que fría.")
    cmin,cmax=min(ch,cc),max(ch,cc)
    cr=cmin/cmax
    n=u*area/cmin
    if abs(1-cr)<1e-8:
        ef=n/(1+n)
    else:
        d=-expm1(-n*(1-cr))
        ef=d/(1-cr+cr*d)
    q=ef*cmin*(th-tc)
    return n,ef,q,th-q/ch,tc+q/cc

def arrhenius(kref,ea,tref,t):
    """Ea kJ/mol, temperatura K, k conserva las unidades de kref."""
    _validar(kref,ea,tref,t)
    if kref<=0 or ea<0 or min(tref,t)<=0:
        raise ValueError("k y temperaturas positivas; energía de activación no negativa.")
    return (kref*exp(ea*1000/8.314462618*(1/tref-1/t)),)

def volumen_reactores(q,k,x):
    """Reacción de primer orden, caudal L/s, k 1/s, volumen L."""
    _validar(q,k,x)
    if min(q,k)<=0 or not 0<=x<1:
        raise ValueError("Caudal y k positivos; conversión desde 0 hasta menos de 1.")
    return q*x/(k*(1-x)), -q*__import__('math').log1p(-x)/k

def fenske(alpha,xd,xb):
    """Etapas mínimas teóricas a reflujo total; volatilidad relativa constante."""
    _validar(alpha,xd,xb)
    if alpha<=1 or not 0<xb<xd<1:
        raise ValueError("α > 1 y 0 < xB < xD < 1.")
    return (log(xd/(1-xd)*(1-xb)/xb)/log(alpha),)

def absorcion(l,g,m,yin,n):
    """Kremser, solvente limpio, flujos molares constantes en base libre de soluto."""
    _validar(l,g,m,yin,n)
    if min(l,g,m)<=0 or yin<0 or n<1 or n>100 or n!=int(n):
        raise ValueError("Flujos y pendiente positivos; 1–100 etapas enteras; Y no negativa.")
    a=l/(m*g)
    # Yout/Yin = 1 / (1 + A + ... + A**N); stable near A=1.
    ratio=1/fsum(a**i for i in range(int(n)+1))
    return a,yin*ratio,1-ratio

def antoine(a,b,c,t):
    """Constantes compatibles con log10(P/mmHg), T en °C."""
    _validar(a,b,c,t)
    if b<=0 or t+c<=0 or t<-273.15:
        raise ValueError("B positivo y T+C positivo; usa el intervalo de validez de las constantes.")
    p=10**(a-b/(c+t))
    return p,p*101.325/760

def van_der_waals(t,v,a,b):
    """T K, V molar m³/mol, a Pa m⁶/mol², b m³/mol."""
    _validar(t,v,a,b)
    if t<=0 or a<0 or b<0 or v<=b:
        raise ValueError("T positiva, a y b no negativos; volumen molar mayor que b.")
    p=8.314462618*t/(v-b)-a/v**2
    if p<=0:
        raise ValueError("El modelo predice presión no positiva: no es un estado gaseoso válido.")
    return p,p*v/(8.314462618*t)

def titulacion_acido(ca,va,cb,vb):
    """Ácido y base fuertes monopróticos; mol/L, mL, 25 °C, actividad ideal."""
    _validar(ca,va,cb,vb)
    if min(ca,va,cb)<=0 or vb<0:
        raise ValueError("Concentraciones y volumen de ácido positivos; base no negativa.")
    d=(ca*va-cb*vb)/(va+vb)
    # electroneutralidad y Kw, estable incluso cerca de equivalencia.
    h=(d+sqrt(d*d+4e-14))/2 if d>=0 else 2e-14/(sqrt(d*d+4e-14)-d)
    return -log10(h),ca*va/cb

def vpn(inversion,flujo,tasa,n):
    """Flujo uniforme anual al final de cada periodo, tasa fraccional."""
    _validar(inversion,flujo,tasa,n)
    if inversion<0 or tasa<=-1 or not 1<=n<=100 or n!=int(n):
        raise ValueError("Inversión no negativa, tasa > -1 y 1–100 periodos enteros.")
    return (fsum(flujo/(1+tasa)**i for i in range(1,int(n)+1))-inversion,)

def incertidumbre_producto(x,ux,y,uy):
    """Propagación lineal, entradas independientes; z=x*y."""
    _validar(x,ux,y,uy)
    if min(ux,uy)<0:
        raise ValueError("Las incertidumbres estándar no pueden ser negativas.")
    return x*y,sqrt((y*ux)**2+(x*uy)**2)

def trapecio(xs,ys):
    _puntos(xs,ys)
    if any(b<=a for a,b in zip(xs,xs[1:])):
        raise ValueError("Para integrar, x debe estar en orden estrictamente creciente.")
    return fsum((b-a)*(u+v)/2 for a,b,u,v in zip(xs,xs[1:],ys,ys[1:]))

def pid(kp,ki,kd,tau,sp,dt,duracion):
    """Proceso unitario de primer orden, PID discreto ideal, sin saturación."""
    _validar(kp,ki,kd,tau,sp,dt,duracion)
    if min(kp,ki,kd)<0 or min(tau,dt,duracion)<=0 or dt>tau/10 or duracion/dt>5000:
        raise ValueError("Ganancias no negativas, dt ≤ tau/10 y máximo 5000 pasos.")
    y=0.; integral=0.; previo=0.; puntos=[]
    # Modelo del proceso integrado exactamente con entrada constante durante dt.
    for i in range(int(duracion/dt)+1):
        error=sp-y
        derivada=-(y-previo)/dt if i else 0.
        u=kp*error+ki*integral+kd*derivada
        if not all(abs(v)<1e9 for v in (u,y,integral)):
            raise ValueError("Simulación divergente: reduce ganancias o paso.")
        puntos.append((i*dt,sp,y,u))
        previo=y
        y+=-expm1(-dt/tau)*(u-y)
        integral+=error*dt
    return puntos
