"""Identidad visual y catálogo de OpenChem."""
from html import escape
import streamlit as st

def aplicar():
    st.markdown("""<style>
    .block-container {max-width:1180px;padding-top:2.4rem;padding-bottom:3rem}
    [data-testid="stSidebar"] {border-right:1px solid rgba(110,130,140,.22)}
    [data-testid="stMetric"] {border:1px solid rgba(110,130,140,.22);border-radius:14px;padding:1rem;background:rgba(29,125,113,.045)}
    [data-testid="stMetricValue"] {font-variant-numeric:tabular-nums;font-size:1.8rem}
    .oc-eyebrow {font-size:.73rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#278678}
    [data-testid="stVerticalBlockBorderWrapper"] {border-radius:16px}
    .oc-hero {border:1px solid rgba(110,130,140,.28);border-radius:22px;padding:clamp(1.3rem,4vw,3rem);background:radial-gradient(circle at 93% 5%,rgba(51,173,150,.20),transparent 48%),linear-gradient(130deg,#102D38,#184C51);margin-bottom:1.5rem}
    .oc-hero .oc-eyebrow{color:#9FE5D5}.oc-hero h1,.oc-hero p{color:#F6FBFB}.oc-hero h1 {font-size:clamp(1.9rem,4vw,3.2rem);line-height:1.1;margin:.65rem 0;font-weight:750;letter-spacing:-.035em}
    .oc-hero p {max-width:42rem;font-size:1.02rem;line-height:1.6;margin:0}
    .oc-card {font-size:.84rem;opacity:.82;line-height:1.45;margin-bottom:.5rem}
    @media (max-width:640px){.block-container{padding-top:1rem}.oc-hero{border-radius:15px}}
    </style>""",unsafe_allow_html=True)

def abrir(grupo,herramienta):
    st.session_state["materia"]=grupo
    st.session_state["herramienta_"+grupo]=herramienta

def inicio(grupos,version):
    st.markdown(f"""<div class="oc-hero"><div class="oc-eyebrow">Plataforma científica abierta · v{escape(version)}</div>
    <h1>Ingeniería química,<br>sin barreras.</h1><p>Calcula, experimenta y comprende los procesos. Modelos educativos, ecuaciones y resultados en un solo espacio.</p></div>""",unsafe_allow_html=True)
    a,b,c=st.columns(3)
    a.metric("Herramientas",sum(map(len,grupos.values())))
    b.metric("Áreas de estudio",len(grupos))
    c.metric("Licencia","MIT")
    st.markdown("### Tu espacio de trabajo")
    st.caption("Explora un concepto, cambia las condiciones y observa cómo responde el modelo.")
    st.subheader("Explora el laboratorio")
    buscar=st.text_input("Buscar herramienta o materia",placeholder="Ej. reactores, Ergun, termodinámica…").strip().casefold()
    import unicodedata
    def normalizar(s):
        return "".join(c for c in unicodedata.normalize("NFD",s.casefold()) if unicodedata.category(c)!="Mn")
    grupos_visibles=[(g,[h for h in hs if normalizar(buscar) in normalizar(g+" "+h)]) for g,hs in grupos.items()]
    grupos_visibles=[(g,hs) for g,hs in grupos_visibles if hs]
    if not grupos_visibles:
        st.info("No hay coincidencias. Prueba con otro término.")
    for i in range(0,len(grupos_visibles),2):
        cols=st.columns(2)
        for col,(g,hs) in zip(cols,grupos_visibles[i:i+2]):
            with col:
                with st.container(border=True):
                    st.markdown("**"+g+"**")
                    st.caption(f"{len(hs)} herramientas")
                    for h in hs:
                        st.button(h,key="home_"+g+"_"+h,on_click=abrir,args=(g,h),use_container_width=True)
    st.divider()
    st.markdown("**Aprende con cada cálculo.** Explora las explicaciones y los gráficos de sensibilidad dentro de cada herramienta.")
    st.caption("Uso académico · No sustituye la validación experimental ni el diseño profesional.")
