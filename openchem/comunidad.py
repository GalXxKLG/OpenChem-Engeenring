"""Centro de aprendizaje y contribución; actividad local de la sesión."""
import streamlit as st
REPO="https://github.com/GalXxKLG/OpenChem-Engeenring"

EJERCICIOS=[
("Balances","Mezcla 100 kg/h al 20% con 50 kg/h al 80% de soluto.","150 kg/h y 40% masa. Soluto: 20+40=60 kg/h."),
("Calor","Calienta 2 kg de agua (Cp=4180 J/kg K) de 20 a 80 °C.","Q=2×4180×60=501600 J=501.6 kJ."),
("Reactores","CA0=1 mol/L; k=0.002 1/s; t=600 s, primer orden.","CA=exp(-1.2)=0.301194 mol/L; X=69.88%."),
("Termodinámica","x1=0.4; P1sat=80 kPa; P2sat=30 kPa. Raoult ideal.","P=50 kPa; y1=0.64."),
("Separación","Extracción de una etapa, K=2, S/F=1.","Fracción extraída 2/3; remanente 1/3."),
("Analítica","Diluye 10 mL de solución 1 mol/L hasta 100 mL.","C2=0.1 mol/L; 0.01 mol de soluto."),
("Fluidos","Q=0.01 m³/s, rho=1000 kg/m³, H=10 m, eficiencia=0.5.","Potencia hidráulica 980.665 W; al eje 1961.33 W."),
("Adsorción","qmax=100 mg/g, K=0.1 L/mg, C=10 mg/L.","Cobertura 0.5 y carga 50 mg/g.")
]

def registrar(grupo,herramienta):
    visitadas=set(st.session_state.get("oc_visitadas",[]))
    visitadas.add((grupo,herramienta))
    st.session_state["oc_visitadas"]=list(visitadas)

def comunidad():
    st.title("OpenChem Academy & Comunidad",anchor=False)
    st.caption("Aprendizaje abierto · contribuciones auténticas")
    a,b,c=st.columns(3)
    a.metric("Ejercicios originales",len(EJERCICIOS))
    b.metric("Herramientas exploradas",len(st.session_state.get("oc_visitadas",[])))
    c.metric("Licencia","MIT")
    st.caption("La actividad mostrada corresponde solo a esta sesión; no se guarda ni se agrega a otros usuarios.")
    t1,t2,t3=st.tabs(["Academy","Contribuye","Impacto y privacidad"])
    with t1:
        st.subheader("Practica antes de ver la solución")
        st.caption("Ejemplos ilustrativos; no son mediciones experimentales.")
        for materia,pregunta,solucion in EJERCICIOS:
            with st.expander(materia+" · "+pregunta):
                st.write(solucion)
        st.link_button("Guía en español",REPO+"/blob/main/docs/es.md")
        st.link_button("English guide",REPO+"/blob/main/docs/en.md")
    with t2:
        st.write("No necesitas programar: aporta un ejercicio original, detecta un error o valida una ecuación con una fuente independiente.")
        st.link_button("Guía para contribuir",REPO+"/blob/main/CONTRIBUTING.md")
        st.link_button("Tareas abiertas",REPO+"/issues")
        st.link_button("Reportar un error o enviar una propuesta",REPO+"/issues/new/choose")
    with t3:
        st.write("No se recopilan identificadores ni estadísticas globales en esta app. Los indicadores del repositorio se consultan en GitHub; las cifras de uso web y descargas se comunicarán únicamente con evidencia.")
        st.link_button("Metodología de impacto",REPO+"/blob/main/docs/impacto.md")
