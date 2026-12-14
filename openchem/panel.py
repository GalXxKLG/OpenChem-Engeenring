"""Pantallas de ingeniería. Los modelos numéricos están separados de Streamlit."""
from io import BytesIO
import pandas as pd
import streamlit as st
from openchem import ingenieria as e

# Etiqueta, valor inicial, paso, formato: se conserva la precisión visible.
def campo(label,value):
    return st.number_input(label,value=float(value),format="%.8g",step=0.01 if abs(value)<1 else 1.0)


def exportar(datos, nombre):
    tabla=pd.DataFrame(datos)
    st.dataframe(tabla,hide_index=True,use_container_width=True)
    a,b=st.columns(2)
    a.download_button("Descargar CSV",tabla.to_csv(index=False).encode("utf-8-sig"),
                      file_name=nombre+".csv",mime="text/csv")
    archivo=BytesIO()
    with pd.ExcelWriter(archivo,engine="openpyxl") as writer:
        tabla.to_excel(writer,index=False,sheet_name="Resultados")
    b.download_button("Descargar Excel",archivo.getvalue(),file_name=nombre+".xlsx",
                      mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")


# Cada ficha define entradas, ecuación, hipótesis, función y salidas.
MODELOS={
    "Balance de materia": (
        "Balances de materia y energía",
        r"F=F_1+F_2,\quad x=\frac{F_1x_1+F_2x_2}{F}",
        "Mezclador estacionario sin reacción. x es fracción másica de un componente.",
        [("Caudal F1 (kg/h)",100),("Fracción x1",0.2),("Caudal F2 (kg/h)",50),("Fracción x2",0.8)],
        e.mezcla,["Caudal total (kg/h)","Fracción másica de salida"]),
    "Mezcla adiabática": (
        "Balances de materia y energía",
        r"T=\frac{F_1C_{p1}T_1+F_2C_{p2}T_2}{F_1C_{p1}+F_2C_{p2}}",
        "Sin calor externo, trabajo, reacción ni cambio de fase; Cp constantes.",
        [("F1 (kg/h)",100),("Cp1 (kJ/kg K)",4.18),("T1 (°C)",20),("F2 (kg/h)",100),("Cp2 (kJ/kg K)",4.18),("T2 (°C)",80)],
        lambda *v:(e.energia_mezcla(*v),),["Temperatura de mezcla (°C)"]),
    "Lecho empacado (Ergun)": (
        "Ingeniería de fluidos",
        r"\frac{\Delta P}{L}=\frac{150\mu(1-\epsilon)^2v}{d_p^2\epsilon^3}+\frac{1.75\rho(1-\epsilon)v^2}{d_p\epsilon^3}",
        "Lecho fijo, partículas esféricas, velocidad superficial y propiedades constantes.",
        [("Viscosidad (Pa s)",0.001),("Densidad (kg/m³)",998),("Velocidad superficial (m/s)",0.02),("Diámetro de partícula (m)",0.005),("Porosidad",0.4),("Altura (m)",1)],
        lambda *v:(*e.ergun(*v),sum(e.ergun(*v))),["Término viscoso (Pa)","Término inercial (Pa)","Caída total (Pa)"]),
    "Conducción multicapa": (
        "Ingeniería de calor",
        r"R=\frac{L_1}{k_1A}+\frac{L_2}{k_2A},\quad \dot Q=\frac{T_1-T_2}{R}",
        "Dos placas planas en serie, régimen estacionario, sin resistencias de contacto.",
        [("k1 (W/m K)",0.8),("Espesor 1 (m)",0.1),("k2 (W/m K)",0.04),("Espesor 2 (m)",0.05),("Área (m²)",2),("T1 (°C)",100),("T2 (°C)",25)],
        e.conduccion,["Calor transferido (W)","Resistencia (K/W)"]),
    "Intercambiador (DTML)": (
        "Ingeniería de calor",
        r"\Delta T_{ml}=\frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)},\quad \dot Q=UA\Delta T_{ml}",
        "Contracorriente ideal, U constante, temperaturas terminales conocidas. Verifica por separado el balance energético.",
        [("U (W/m² K)",300),("Área (m²)",10),("Entrada caliente (°C)",90),("Salida caliente (°C)",60),("Entrada fría (°C)",20),("Salida fría (°C)",40)],
        e.intercambiador,["DTML (K)","Potencia térmica estimada (W)"]),
    "Batch de segundo orden": (
        "Reactores homogéneos",
        r"C_A=\frac{C_{A0}}{1+kC_{A0}t}",
        "Reacción irreversible, -rA=k CA²; reactor isotérmico, volumen constante.",
        [("CA0 (mol/L)",1),("k (L/mol s)",0.01),("Tiempo (s)",100)],
        lambda *v:(e.batch_segundo(*v),),["CA (mol/L)"]),
    "Batch reversible A ⇌ B": (
        "Reactores homogéneos",
        r"C_A=C_{A,eq}+(C_{A0}-C_{A,eq})e^{-(k_1+k_2)t}",
        "Reacción reversible de primer orden en ambas direcciones, volumen constante.",
        [("CA0 (mol/L)",1),("CB0 (mol/L)",0),("k1 (1/s)",0.002),("k2 (1/s)",0.0009),("Tiempo (s)",600)],
        e.batch_reversible,["CA (mol/L)","CB (mol/L)"]),
    "Equilibrio ideal (Raoult)": (
        "Termodinámica y separación",
        r"P=x_1P_1^{sat}+(1-x_1)P_2^{sat},\quad y_1=x_1P_1^{sat}/P",
        "Punto de burbuja binario isotérmico, mezcla líquida y vapor ideales.",
        [("x1 (fracción molar)",0.4),("Psat1 (kPa)",80),("Psat2 (kPa)",30)],
        e.raoult,["Presión de burbuja (kPa)","y1 (fracción molar)"]),
    "Equilibrio no ideal (Margules)": (
        "Termodinámica y separación",
        r"\ln\gamma_1=A x_2^2,\quad\ln\gamma_2=A x_1^2,\quad P=\sum_i x_i\gamma_iP_i^{sat}",
        "Margules simétrico de un parámetro adimensional; vapor ideal. No considera separación líquido-líquido.",
        [("x1 (fracción molar)",0.4),("Parámetro A",1.2),("Psat1 (kPa)",80),("Psat2 (kPa)",30)],
        e.margules,["Gamma 1","Gamma 2","Presión de burbuja (kPa)","y1"]),
    "Separador flash binario": (
        "Termodinámica y separación",
        r"\sum_i\frac{z_i(K_i-1)}{1+\beta(K_i-1)}=0",
        "Flash isotérmico con relaciones K dadas. Se resuelve Rachford-Rice por bisección; una fase ausente no tiene composición.",
        [("z1 (fracción molar)",0.5),("K1",2),("K2",0.5)],
        e.flash_binario,["Fracción vaporizada","x1 líquido","y1 vapor"]),
    "Difusión (Fick)": (
        "Fenómenos de transporte",
        r"J=D\frac{C_1-C_2}{L},\quad \dot n=JA",
        "Difusión 1D estacionaria sin reacción ni convección; D constante.",
        [("Difusividad (m²/s)",0.00001),("Área (m²)",1),("Espesor (m)",0.01),("C1 (mol/m³)",5),("C2 (mol/m³)",1)],
        e.fick,["Flujo molar (mol/m² s)","Tasa molar (mol/s)"]),
    "Respuesta de tanque": (
        "Control de procesos",
        r"h(t)=h_0+\Delta h(1-e^{-t/\tau})",
        "Modelo lineal de primer orden ante escalón; Δh es el cambio de nivel final, no el caudal.",
        [("Nivel inicial (m)",1),("Cambio final de nivel (m)",0.5),("Constante de tiempo (s)",30),("Tiempo (s)",60)],
        lambda *v:(e.tanque_primer_orden(*v),),["Nivel (m)"]),
    "Huella de carbono eléctrica": (
        "Ingeniería sustentable",
        r"E_{CO_2e}=E_{el}FE,\quad I=E_{CO_2e}/m",
        "Estimación de emisiones indirectas eléctricas. Introduce un factor de emisión documentado; no es un ACV completo.",
        [("Consumo eléctrico (kWh)",100),("Factor de emisión (kg CO₂e/kWh; ejemplo)",0.4),("Producción (kg)",50)],
        e.emisiones,["Emisiones (kg CO₂e)","Intensidad (kg CO₂e/kg producto)"]),
}

NUMERICOS=["Interpolación Newton / Lagrange","Regresión lineal"]
GRUPOS={}
for nombre,modelo in MODELOS.items():
    GRUPOS.setdefault(modelo[0],[]).append(nombre)
GRUPOS["Métodos numéricos"]=NUMERICOS


def _numericos(nombre):
    st.header(nombre)
    st.caption("Introduce pares x,y. Utiliza punto decimal y una fila por par. Máximo 50 puntos.")
    texto=st.text_area("Datos x,y","0,1\n1,3\n2,5\n3,7",height=140)
    try:
        filas=[tuple(float(v.strip()) for v in linea.split(",")) for linea in texto.splitlines() if linea.strip()]
        if not all(len(f)==2 for f in filas):
            raise ValueError("Cada fila debe contener exactamente dos números.")
        xs,ys=map(list,zip(*filas)) if filas else ([],[])
    except ValueError:
        st.error("Formato incorrecto. Usa, por ejemplo, 1.5,2.3 en cada línea.")
        return
    if nombre==NUMERICOS[0]:
        st.latex(r"P(x)=\sum_i y_i\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}")
        x=campo("x a evaluar",1.5)
        a,b=e.lagrange(xs,ys,x),e.newton(xs,ys,x)
        if not min(xs)<=x<=max(xs):
            st.warning("Extrapolación: el resultado puede no ser confiable.")
        st.metric("Lagrange",f"{a:.9g}")
        st.metric("Newton",f"{b:.9g}")
        st.caption("Los dos métodos representan el mismo polinomio; puede haber diferencias de redondeo.")
        exportar({"Método":["Lagrange","Newton"],"x":[x,x],"P(x)":[a,b]},"interpolacion")
    else:
        st.latex(r"y=mx+b")
        m,b,r2=e.regresion_lineal(xs,ys)
        st.metric("Pendiente",f"{m:.9g}")
        st.metric("Intercepto",f"{b:.9g}")
        st.metric("R²",f"{r2:.6g}" if r2 is not None else "Indeterminado")
        df=pd.DataFrame({"x":xs,"Medido":ys,"Ajuste":[m*x+b for x in xs]})
        st.line_chart(df.sort_values("x").set_index("x"))
        exportar(df,"regresion")


def mostrar(nombre):
    if nombre in NUMERICOS:
        _numericos(nombre)
        return
    _,formula,nota,entradas,funcion,salidas=MODELOS[nombre]
    st.header(nombre)
    st.latex(formula)
    st.caption(nota)
    cols=st.columns(2)
    vals=[]
    for i,(label,valor) in enumerate(entradas):
        with cols[i%2]:
            vals.append(campo(label,valor))
    resultados=funcion(*vals)
    st.subheader("Resultados")
    for label,valor in zip(salidas,resultados):
        st.metric(label,f"{valor:.8g}" if valor is not None else "Fase ausente")
    with st.expander("Procedimiento y datos de cálculo",expanded=True):
        st.markdown("**1. Datos de entrada y unidades**")
        st.table(pd.DataFrame({"Variable":[i[0] for i in entradas],"Valor":vals}))
        st.markdown("**2. Modelo matemático**")
        st.latex(formula)
        st.markdown("**3. Evaluación numérica**")
        st.write("Se sustituyen los valores de la tabla anterior en el modelo y se obtienen los resultados siguientes.")
    exportar({"Variable":[i[0] for i in entradas]+salidas,
              "Valor":vals+[v if v is not None else "Fase ausente" for v in resultados],
              "Tipo":["Entrada"]*len(vals)+["Resultado"]*len(salidas)}, "openchem_resultados")
