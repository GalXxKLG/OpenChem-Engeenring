"""Sistema visual y navegación del laboratorio OpenChem."""
from html import escape
import unicodedata
import streamlit as st

META={
"Fundamentos":("01","ƒ(x)","Gases, unidades y principios básicos."),
"Balances de materia y energía":("02","⇄","Conservación de masa y energía en procesos."),
"Ingeniería de fluidos":("03","≈","Tuberías, bombeo y lechos de partículas."),
"Ingeniería de calor":("04","ΔT","Conducción, convección e intercambiadores."),
"Reactores homogéneos":("05","k","Cinética, conversión y dimensionamiento."),
"Termodinámica y separación":("06","P–x","Equilibrio, destilación y operaciones de separación."),
"Fenómenos de transporte":("07","∇","Difusión y transferencia de materia."),
"Control de procesos":("08","PID","Dinámica, respuesta y regulación de procesos."),
"Ingeniería sustentable":("09","CO₂","Indicadores ambientales y emisiones."),
"Química analítica":("10","pH","Titulación, dilución e incertidumbre."),
"Ingeniería de proyectos":("11","VPN","Evaluación económica de alternativas."),
"Métodos numéricos":("12","∫","Ajuste, interpolación e integración."),
}

def aplicar():
    st.markdown("""<style>
    :root{--oc-ink:#17323d;--oc-green:#087e70;--oc-line:#dce6e8;--oc-muted:#536b75}
    .stApp{background:#f5f8fa}
    .block-container{max-width:1320px;padding-top:2.6rem;padding-bottom:3.5rem}
    [data-testid="stHeader"]{background:rgba(245,248,250,.95)}
    [data-testid="stSidebar"]{border-right:1px solid #dce6e8;background:#fff}
    [data-testid="stSidebar"] [data-testid="stSidebarContent"]{padding-top:.5rem}
    [data-testid="stVerticalBlockBorderWrapper"],[data-testid="stVerticalBlock"] > [data-testid="stVerticalBlockBorderWrapper"]{border-radius:18px}
    [data-testid="stMetric"]{background:#fff;border:1px solid #dce6e8;border-radius:16px;padding:1.15rem;box-shadow:0 2px 7px rgba(23,50,61,.035)}
    [data-testid="stMetricLabel"]{color:#536b75;font-weight:600}
    [data-testid="stMetricValue"]{color:#17323d;font-size:clamp(1.1rem,2.1vw,1.85rem);font-variant-numeric:tabular-nums;letter-spacing:-.035em}
    [data-testid="stMetricValue"]>div{white-space:normal;overflow-wrap:anywhere}
    .stButton button,.stDownloadButton button{border-radius:10px;min-height:2.65rem;font-weight:550;transition:background .16s,border-color .16s,box-shadow .16s}
    .stButton button:hover,.stDownloadButton button:hover{box-shadow:0 3px 12px rgba(8,126,112,.12);border-color:#087e70}
    .stButton button:focus-visible,.stDownloadButton button:focus-visible{outline:2px solid #087e70;outline-offset:2px}
    [data-baseweb="input"],[data-baseweb="select"]>div{border-radius:10px}
    [data-testid="stExpander"] details{background:#fff;border:1px solid #dce6e8;border-radius:12px}
    [data-testid="stTabs"] [role="tablist"]{gap:.8rem;border-bottom:1px solid #dce6e8}
    [data-testid="stTabs"] [role="tab"]{font-weight:600;padding:.65rem .2rem}
    .oc-brand{display:flex;align-items:center;gap:12px;margin:0 0 1.6rem;color:#17323d}
    .oc-logo{width:42px;height:42px;display:grid;place-items:center;border-radius:12px;background:#103944;color:#a8efda;font-size:22px;font-weight:700;flex:none}
    .oc-brand strong{font-size:1.18rem;letter-spacing:-.035em;display:block;line-height:1.15}
    .oc-brand small{font-size:.66rem;letter-spacing:.13em;color:#536b75}
    .oc-kicker{font-size:.72rem;font-weight:750;letter-spacing:.14em;text-transform:uppercase;color:#087e70}
    .oc-hero{position:relative;overflow:hidden;background:radial-gradient(ellipse at 92% 8%,#205c60 0%,transparent 55%),#102e39;border-radius:24px;padding:clamp(1.65rem,4vw,3.7rem);color:#fff;display:grid;grid-template-columns:1.35fr 1fr;align-items:center;gap:2rem;box-shadow:0 14px 35px rgba(16,46,57,.12)}
    .oc-hero .oc-kicker{color:#9de9d4}
    .oc-hero h1{color:#fff;font-size:clamp(2.1rem,4vw,3.65rem);letter-spacing:-.055em;line-height:1.04;margin:.85rem 0 1rem;font-weight:760;padding:0}
    .oc-hero p{color:#d1e4e7;font-size:1.02rem;line-height:1.65;max-width:38rem}
    .oc-hero svg{width:100%;height:auto;max-height:280px}
    .oc-tag{display:inline-block;border:1px solid #729a9b55;color:#bce5dd;background:#ffffff0c;padding:.35rem .65rem;border-radius:999px;font-size:.72rem;margin:.3rem .35rem .2rem 0}
    .oc-stat{background:#fff;border:1px solid #dce6e8;border-radius:14px;padding:1rem 1.15rem;min-height:94px}
    .oc-stat strong{display:block;color:#17323d;font-size:1.75rem;letter-spacing:-.04em;line-height:1.2}
    .oc-stat span{color:#536b75;font-size:.8rem}
    .oc-feature{padding:1.05rem 0 .55rem;display:flex;gap:.85rem;align-items:flex-start}
    .oc-feature .oc-logo{width:36px;height:36px;border-radius:10px;font-size:17px;background:#dcefe9;color:#087e70}
    .oc-feature p,.oc-area p{color:#536b75;font-size:.86rem;line-height:1.5;margin:.35rem 0}
    .oc-area{min-height:132px;padding:.2rem .15rem}
    .oc-area-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem}
    .oc-area-icon{font-weight:650;font-size:1.12rem;color:#087e70;background:#e3f1ed;border-radius:11px;padding:.52rem .65rem;min-width:42px;text-align:center}
    .oc-area-index{font-family:monospace;color:#627981;font-size:.75rem}
    .oc-area strong{color:#17323d;font-size:1.08rem;line-height:1.25}
    .oc-toolhead{background:#fff;border:1px solid #dce6e8;border-radius:18px;border-left:4px solid #087e70;padding:1.3rem 1.55rem;margin-bottom:.7rem}
    .oc-toolhead h1{color:#17323d;font-size:clamp(1.65rem,3vw,2.35rem);letter-spacing:-.04em;margin:.42rem 0;line-height:1.15;padding:0}
    .oc-toolhead p{color:#536b75;margin:.35rem 0;font-size:.94rem;line-height:1.5}
    .oc-section{font-size:.72rem;letter-spacing:.11em;text-transform:uppercase;font-weight:750;color:#087e70;margin:.15rem 0 .55rem}
    .oc-note{border-left:3px solid #087e70;background:#e8f4ef;padding:.95rem 1.1rem;border-radius:0 12px 12px 0;color:#17323d;font-size:.92rem;line-height:1.6}
    .oc-note strong{display:block;font-size:.75rem;letter-spacing:.06em;text-transform:uppercase;margin-bottom:.35rem;color:#12675e}
    .oc-footer{border-top:1px solid #dce6e8;margin-top:2rem;padding:1.25rem 0;color:#536b75;display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;font-size:.78rem}
    @media(max-width:800px){.block-container{padding-top:1.4rem}.oc-hero{grid-template-columns:1fr;gap:.8rem}.oc-hero svg{max-height:155px}.oc-toolhead{padding:1rem}.oc-area{min-height:0}}
    @media(prefers-reduced-motion:reduce){*{transition:none!important}}
    </style>""",unsafe_allow_html=True)

def marca(version):
    st.markdown(f'<div class="oc-brand"><div class="oc-logo">OC</div><div><strong>OpenChem</strong><small>ENGINEERING · {escape(version)}</small></div></div>',unsafe_allow_html=True)

def abrir(grupo,herramienta):
    st.session_state["materia"]=grupo
    st.session_state["herramienta_"+grupo]=herramienta

def volver():
    st.session_state["materia"]="Inicio"

def guardar_reciente(grupo,herramienta):
    actual=(grupo,herramienta)
    recientes=st.session_state.get("recientes",[])
    st.session_state["recientes"]=[actual]+[r for r in recientes if r!=actual][:3]

def favorito(grupo,herramienta):
    clave=(grupo,herramienta)
    lista=st.session_state.get("favoritos",[])
    st.session_state["favoritos"]=[x for x in lista if x!=clave] if clave in lista else lista+[clave]

def normalizar(s):
    return "".join(c for c in unicodedata.normalize("NFD",s.casefold()) if unicodedata.category(c)!="Mn")

def seccion(texto):
    st.markdown(f'<div class="oc-section">{escape(texto)}</div>',unsafe_allow_html=True)

def lectura(texto):
    st.markdown(f'<div class="oc-note"><strong>Lectura de ingeniería</strong>{escape(texto)}</div>',unsafe_allow_html=True)

def encabezado(grupo,herramienta,concepto):
    _,simbolo,desc=META.get(grupo,("","ƒ",grupo))
    st.markdown(f'<div class="oc-toolhead"><div class="oc-kicker">Laboratorio / {escape(grupo)} · {escape(simbolo)}</div><h1>{escape(herramienta)}</h1><p>{escape(concepto)}</p></div>',unsafe_allow_html=True)
    a,b,c=st.columns([1,1,2])
    a.button("← Inicio",on_click=volver,key="regreso_inicio")
    marcado=(grupo,herramienta) in st.session_state.get("favoritos",[])
    b.button("★ Guardado" if marcado else "☆ Guardar",on_click=favorito,args=(grupo,herramienta),key="favorito_actual",help="Guarda esta herramienta durante tu sesión.")
    c.caption("Modelo educativo · unidades y supuestos explícitos")

def pie(version):
    st.markdown(f'<div class="oc-footer"><span>OpenChem Engineering · v{escape(version)} · MIT</span><span>Modelos educativos · verifica antes de aplicar en procesos reales.</span></div>',unsafe_allow_html=True)

def inicio(grupos,version):
    n=sum(map(len,grupos.values()))
    st.markdown(f"""<div class="oc-hero"><div><div class="oc-kicker">Open science / Chemical engineering · v{escape(version)}</div>
    <h1>La ingeniería,<br>en tus manos.</h1><p>Un laboratorio digital para explorar modelos, resolver problemas y entender el comportamiento de los procesos químicos.</p>
    <span class="oc-tag">Código abierto</span><span class="oc-tag">En español</span><span class="oc-tag">Sin instalación</span></div>
    <svg viewBox="0 0 360 260" role="img" aria-label="Diagrama conceptual de proceso con reactor, intercambiador y tanque"><defs><pattern id="ocgrid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#99e6d4" stroke-opacity=".12"/></pattern></defs>
    <rect width="360" height="260" rx="14" fill="url(#ocgrid)" stroke="#99e6d4" stroke-opacity=".2"/>
    <g fill="none" stroke="#8fe2cf" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M18 81H62V63H90 M145 81H186V117H211 M277 117H335 M117 142V185H244V150" stroke-dasharray="5 4"/>
    <rect x="90" y="42" width="55" height="100" rx="24"/><path d="M90 91H145 M117 29V113 M104 113H130"/><circle cx="117" cy="29" r="6"/>
    <rect x="211" y="87" width="66" height="63" rx="13"/><path d="M221 99L267 138 M221 138L267 99"/>
    <path d="M244 185V208H335"/><rect x="278" y="176" width="36" height="62" rx="7"/><path d="M278 207H314"/>
    <circle cx="62" cy="81" r="4" fill="#8fe2cf"/><circle cx="186" cy="117" r="4" fill="#8fe2cf"/><circle cx="335" cy="117" r="4" fill="#8fe2cf"/>
    </g><g font-size="10" fill="#c1e9e3" font-family="monospace"><text x="18" y="68">F-01</text><text x="91" y="160">R-101</text><text x="213" y="78">HX-201</text><text x="277" y="250">V-301</text><text x="18" y="235">PROCESS / 01</text></g></svg></div>""",unsafe_allow_html=True)
    a,b=st.columns(2)
    a.button("Abrir laboratorio →",type="primary",use_container_width=True,on_click=abrir,args=("Fundamentos",grupos["Fundamentos"][0]))
    b.link_button("Ver código en GitHub ↗","https://github.com/GalXxKLG/OpenChem-Engeenring",use_container_width=True)
    for col,(valor,label) in zip(st.columns(4),[(str(n),"Herramientas"),(str(len(grupos)),"Áreas académicas"),("MIT","Licencia abierta"),("ES","Idioma")]):
        col.markdown(f'<div class="oc-stat"><strong>{escape(valor)}</strong><span>{escape(label)}</span></div>',unsafe_allow_html=True)
    for col,(icon,t,d) in zip(st.columns(3),[("ƒ","Calcula","Modelos con unidades, ecuaciones y resultados."),("↗","Visualiza","Curvas y sensibilidad de las variables."),("◎","Comprende","Explicaciones, supuestos y lectura física.")]):
        col.markdown(f'<div class="oc-feature"><div class="oc-logo">{icon}</div><div><strong>{t}</strong><p>{d}</p></div></div>',unsafe_allow_html=True)
    st.divider()
    st.subheader("Aprende y contribuye",anchor=False)
    st.caption("Ejercicios originales, guías bilingües y tareas reales para la comunidad.")
    st.button("Abrir Academy y comunidad →",on_click=lambda:st.session_state.update({"materia":"Academy y comunidad"}),use_container_width=True)
    st.divider()
    st.subheader("Catálogo de herramientas",anchor=False)
    buscar=st.text_input("Buscar en el laboratorio",placeholder="Ej. Ergun, reactores, calor, pH…")
    if buscar.strip():
        coincidencias=[(g,h) for g,hs in grupos.items() for h in hs if normalizar(buscar.strip()) in normalizar(g+" "+h)]
        st.caption(f"{len(coincidencias)} coincidencias")
        if not coincidencias: st.info("No encontramos coincidencias. Intenta con otra materia o concepto.")
        for g,h in coincidencias:
            st.button(h,key="home_"+g+"_"+h,on_click=abrir,args=(g,h),use_container_width=True,help=g)
    else:
        favoritos=st.session_state.get("favoritos",[])
        recientes=st.session_state.get("recientes",[])
        for titulo,items in [("Guardados",favoritos),("Últimas herramientas",recientes)]:
            if items:
                st.markdown("**"+titulo+"**")
                cols=st.columns(min(4,len(items)))
                for i,(g,h) in enumerate(items):
                    cols[i%len(cols)].button(h,key=titulo+g+h,on_click=abrir,args=(g,h),use_container_width=True)
        grupos_ordenados=sorted(grupos.items(),key=lambda p:META.get(p[0],("99",))[0])
        for i in range(0,len(grupos_ordenados),3):
            for col,(g,hs) in zip(st.columns(3),grupos_ordenados[i:i+3]):
                with col:
                    with st.container(border=True):
                        num,icon,desc=META.get(g,("","ƒ",g))
                        st.markdown(f'<div class="oc-area"><div class="oc-area-top"><span class="oc-area-icon">{escape(icon)}</span><span class="oc-area-index">{escape(num)} / {len(hs):02d} MODELOS</span></div><strong>{escape(g)}</strong><p>{escape(desc)}</p></div>',unsafe_allow_html=True)
                        st.button("Explorar área →",key="area_"+g,on_click=abrir,args=(g,hs[0]),use_container_width=True)
                        with st.expander("Ver herramientas"):
                            for h in hs:
                                st.button(h,key="home_"+g+"_"+h,on_click=abrir,args=(g,h),use_container_width=True)
    pie(version)
