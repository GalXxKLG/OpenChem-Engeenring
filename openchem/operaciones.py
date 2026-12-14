"""Operaciones adicionales para el laboratorio educativo."""
from openchem.ingenieria import _validar

def reaccion(fa,x,fb):
    """A → 2B, sin otras especies, flujo molar mol/s."""
    _validar(fa,x,fb)
    if min(fa,fb)<0 or not 0<=x<=1:
        raise ValueError("Flujos no negativos y conversión entre 0 y 1.")
    a,b=fa*(1-x),fb+2*fa*x
    return a,b,a+b

def extraccion(k,ratio):
    """Una etapa, soluto diluido, fases inmiscibles, K en base másica."""
    _validar(k,ratio)
    if min(k,ratio)<0:
        raise ValueError("Coeficiente y relación de solvente no negativos.")
    extraido=k*ratio/(1+k*ratio)
    return extraido,1-extraido

def langmuir(qmax,k,c):
    """qmax mg/g, K L/mg, C mg/L."""
    _validar(qmax,k,c)
    if min(qmax,k,c)<0:
        raise ValueError("Todas las entradas deben ser no negativas.")
    theta=k*c/(1+k*c)
    return qmax*theta,theta

def conveccion(h,a,ts,tf):
    """h W/m² K, A m², temperaturas °C."""
    _validar(h,a,ts,tf)
    if min(h,a)<=0 or min(ts,tf)<-273.15:
        raise ValueError("h y área positivos, temperaturas físicas.")
    return (h*a*(ts-tf),)

def dilucion(c,v1,v2):
    """Concentración mol/L, volúmenes mL."""
    _validar(c,v1,v2)
    if c<0 or v1<=0 or v2<v1:
        raise ValueError("C no negativa y volumen final no menor que el inicial positivo.")
    return (c*v1/v2,c*v1/1000)

def pelicula(k,a,cs,cb):
    """Coeficiente m/s, área m², concentraciones mol/m³."""
    _validar(k,a,cs,cb)
    if min(k,a)<=0 or min(cs,cb)<0:
        raise ValueError("Coeficiente y área positivos, concentraciones no negativas.")
    j=k*(cs-cb)
    return j,j*a
