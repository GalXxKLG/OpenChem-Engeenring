"""Interfaz web de OpenChem Engineering."""

import pandas as pd
import streamlit as st
from openchem.panel import GRUPOS, mostrar, teoria
from openchem.aprendizaje import GUIA
from openchem.visualizacion import sensibilidad, curva
from openchem import __version__
from openchem.comunidad import comunidad, registrar
from openchem.diseno import aplicar, inicio, marca, encabezado, guardar_reciente, pie, lectura, seccion as rotulo

from openchem.calculos import (
    R, calor_sensible, concentracion_batch_primer_orden, convertir,
    conversion_cstr_primer_orden, conversion_pfr_primer_orden,
    factor_friccion_darcy, gas_ideal, perdida_presion_darcy, reynolds,
)

st.set_page_config(page_title="OpenChem Engineering", page_icon="⚗️", layout="wide")
aplicar()
with st.sidebar:
    marca(__version__)

st.sidebar.caption("ESPACIO DE TRABAJO")
grupos = {
    "Fundamentos": ["Gas ideal", "Flujo en tuberías", "Calor sensible", "Reactores", "Conversión de unidades"],
    **GRUPOS,
}
grupo = st.sidebar.selectbox("Materia", ["Inicio", "Academy y comunidad", *grupos], key="materia")
if grupo == "Inicio":
    inicio(grupos,__version__)
    st.stop()
if grupo == "Academy y comunidad":
    comunidad()
    pie(__version__)
    st.stop()
seccion = st.sidebar.radio("Herramientas", grupos[grupo],key="herramienta_"+grupo)
guardar_reciente(grupo,seccion)
registrar(grupo,seccion)
encabezado(grupo,seccion,GUIA[seccion][0])
st.sidebar.divider()
st.sidebar.link_button("Código fuente ↗","https://github.com/GalXxKLG/OpenChem-Engeenring",use_container_width=True)
st.sidebar.caption("Selecciona una materia para explorar sus herramientas.")
try:
    if seccion == "Gas ideal":
        teoria(seccion)
        rotulo("01 / Modelo y parámetros")
        st.latex(r"n = \frac{PV}{RT}")
        a, b, c = st.columns(3)
        p = a.number_input("Presión absoluta (Pa)", min_value=0.001, value=101325.0)
        v = b.number_input("Volumen (m³)", min_value=0.000001, value=0.024, step=0.001, format="%.6f")
        t = c.number_input("Temperatura (K)", min_value=0.001, value=298.15)
        st.metric("Cantidad de sustancia", f"{gas_ideal(p, v, t):.6g} mol")
        st.write(f"Sustitución: n = ({p:g} × {v:g}) / ({R:.7g} × {t:g})")
        lectura(GUIA[seccion][1])
        sensibilidad(seccion,[("Presión (Pa)",p),("Volumen (m³)",v),("Temperatura (K)",t)],[p,v,t],lambda *z:(gas_ideal(*z),),["Cantidad (mol)"],[gas_ideal(p,v,t)])
    elif seccion == "Flujo en tuberías":
        teoria(seccion)
        rotulo("01 / Modelo y parámetros")
        st.latex(r"Re=\frac{\rho v D}{\mu},\quad \Delta P=f\frac{L}{D}\frac{\rho v^2}{2}")
        a, b, c = st.columns(3)
        rho = a.number_input("Densidad (kg/m³)", min_value=0.001, value=998.0)
        mu = b.number_input("Viscosidad dinámica (Pa·s)", min_value=1e-8, value=0.001, format="%.6f")
        vel = c.number_input("Velocidad media (m/s)", min_value=0.0, value=1.0)
        d = a.number_input("Diámetro interno (m)", min_value=0.000001, value=0.05, step=0.001, format="%.6f")
        lon = b.number_input("Longitud (m)", min_value=0.0, value=10.0)
        rr = c.number_input("Rugosidad relativa ε/D (-)", min_value=0.0, max_value=0.05, value=0.0001, format="%.5f")
        re = reynolds(rho, vel, d, mu)
        st.metric("Número de Reynolds", f"{re:,.1f}")
        if re == 0:
            st.write("Fluido en reposo; caída de presión por fricción = 0 Pa.")
        elif 2300 <= re < 4000:
            st.warning("Régimen transicional: no se calcula el factor de fricción.")
        else:
            f = factor_friccion_darcy(re, rr)
            st.metric("Factor Darcy", f"{f:.5f}")
            st.metric("Caída de presión", f"{perdida_presion_darcy(f,lon,d,rho,vel):,.2f} Pa")
            st.caption("Laminar: 64/Re. Turbulento: Swamee-Jain. Sin pérdidas menores.")
        lectura(GUIA[seccion][1])
        def modelo_flujo(rho,mu,vel,d,lon,rr):
            re=reynolds(rho,vel,d,mu)
            if re==0:
                return re,0.
            if 2300<=re<4000:
                return re,None
            return re,perdida_presion_darcy(factor_friccion_darcy(re,rr),lon,d,rho,vel)
        vf=[rho,mu,vel,d,lon,rr]
        sensibilidad(seccion,list(zip(["Densidad (kg/m³)","Viscosidad (Pa s)","Velocidad (m/s)","Diámetro (m)","Longitud (m)","Rugosidad relativa"],vf)),vf,modelo_flujo,["Reynolds","Caída de presión (Pa)"],modelo_flujo(*vf),2)
    elif seccion == "Calor sensible":
        teoria(seccion)
        rotulo("01 / Modelo y parámetros")
        st.latex(r"Q=mc_p(T_f-T_i)")
        a, b = st.columns(2)
        masa = a.number_input("Masa (kg)", min_value=0.0, value=2.0)
        cp = b.number_input("Cp constante (J/(kg·K))", min_value=0.00001, value=4180.0)
        ti = a.number_input("Temperatura inicial (°C)", value=20.0)
        tf = b.number_input("Temperatura final (°C)", value=80.0)
        st.metric("Calor transferido", f"{calor_sensible(masa,cp,ti,tf)/1000:,.3f} kJ")
        st.caption("Q positivo: calentamiento; Q negativo: enfriamiento. Sin cambio de fase.")
        lectura(GUIA[seccion][1])
        sensibilidad(seccion,[("Masa (kg)",masa),("Cp (J/kg K)",cp),("Ti (°C)",ti),("Tf (°C)",tf)],[masa,cp,ti,tf],lambda *z:(calor_sensible(*z)/1000,),["Calor (kJ)"],[calor_sensible(masa,cp,ti,tf)/1000],3)
    elif seccion == "Reactores":
        teoria(seccion)
        rotulo("01 / Modelo y parámetros")
        st.latex(r"C_A(t)=C_{A0}e^{-kt},\quad X_{CSTR}=\frac{k\tau}{1+k\tau},\quad X_{PFR}=1-e^{-k\tau}")
        a, b, c = st.columns(3)
        c0 = a.number_input("Concentración inicial (mol/L)", min_value=0.0, value=1.0)
        k = b.number_input("Constante k (1/s)", min_value=0.0, value=0.002, format="%.5f")
        tiempo = c.number_input("Tiempo / residencia (s)", min_value=0.0, value=600.0)
        st.metric("Batch: concentración final", f"{concentracion_batch_primer_orden(c0,k,tiempo):.5f} mol/L")
        col1, col2 = st.columns(2)
        col1.metric("Conversión CSTR", f"{conversion_cstr_primer_orden(k,tiempo)*100:.2f} %")
        col2.metric("Conversión PFR", f"{conversion_pfr_primer_orden(k,tiempo)*100:.2f} %")
        tiempos = [max(tiempo, 1.0)*i/100 for i in range(101)]
        datos = pd.DataFrame({"Tiempo (s)": tiempos, "Concentración Batch (mol/L)": [
            concentracion_batch_primer_orden(c0,k,x) for x in tiempos
        ]})
        st.line_chart(datos.set_index("Tiempo (s)"))
        conv=pd.DataFrame({"Tiempo (s)":tiempos,"CSTR (%)":[100*conversion_cstr_primer_orden(k,x) for x in tiempos],"PFR (%)":[100*conversion_pfr_primer_orden(k,x) for x in tiempos]})
        st.line_chart(conv.set_index("Tiempo (s)"))
        lectura(GUIA[seccion][1])
        st.download_button("Descargar datos CSV", datos.to_csv(index=False).encode("utf-8-sig"),
                           file_name="reactor_batch.csv", mime="text/csv")
        st.caption("Reacción irreversible, isotérmica, volumen constante y reactores ideales.")
    elif seccion == "Conversión de unidades":
        teoria(seccion)
        rotulo("01 / Modelo y parámetros")
        opciones = {
            "Presión": ["Pa","kPa","bar","atm","psi"],
            "Energía": ["J","kJ","cal","kcal"],
            "Caudal": ["m³/s","m³/h","L/s","L/min"],
            "Temperatura": ["°C","K","°F"],
        }
        mag = st.selectbox("Magnitud", list(opciones))
        a,b,c = st.columns(3)
        valor = a.number_input("Valor", value=1.0)
        origen = b.selectbox("Desde", opciones[mag])
        destino = c.selectbox("Hasta", opciones[mag], index=1)
        st.metric("Resultado", f"{convertir(valor,origen,destino,mag):.8g} {destino}")
        lectura(GUIA[seccion][1])
        sensibilidad(seccion,[(f"Entrada ({origen})",valor)],[valor],lambda x:(convertir(x,origen,destino,mag),),[f"Salida ({destino})"],[convertir(valor,origen,destino,mag)])
    else:
        mostrar(seccion)
except (ValueError, OverflowError, ZeroDivisionError) as error:
    st.error(str(error))

pie(__version__)
