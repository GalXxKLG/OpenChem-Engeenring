"""Pantallas de ingeniería. Los modelos numéricos están separados de Streamlit."""
from io import BytesIO
import pandas as pd
import streamlit as st
from openchem import ingenieria as e
from openchem import avanzados as a
from openchem import operaciones as o
from openchem.aprendizaje import GUIA, interpretar
from openchem.visualizacion import sensibilidad, curva
from openchem.diseno import seccion as rotulo, lectura
from openchem.didactica import detalle, comparativa

# Etiqueta, valor inicial, paso, formato: se conserva la precisión visible.
def campo(label,value,key=None):
    paso=max(abs(value)/100,1e-9) if value else .01
    return st.number_input(label,value=float(value),format="%.8g",step=float(paso),key=key,help="Unidades según la etiqueta. Valor inicial ilustrativo: "+str(value))


def exportar(datos, nombre):
    tabla=pd.DataFrame(datos)
    with st.expander("Tabla de datos y resultados"):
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


MODELOS.update({
 "Potencia de bombeo": ("Ingeniería de fluidos",r"\dot W_h=\rho g QH,\quad \dot W_{eje}=\dot W_h/\eta",
 "Altura manométrica total dada; no incluye pérdidas eléctricas del motor.",
 [("Caudal (m³/s)",.01),("Densidad (kg/m³)",998),("Altura (m)",15),("Eficiencia",.75)],a.bomba,["Potencia hidráulica (W)","Potencia al eje (W)"]),
 "Velocidad mínima de fluidización": ("Ingeniería de fluidos",r"Ar=\frac{gd_p^3\rho_f(\rho_p-\rho_f)}{\mu^2},\quad Re_{mf}=\sqrt{33.7^2+0.0408Ar}-33.7",
 "Correlación Wen–Yu para partículas aproximadamente esféricas; no predice expansión ni arrastre.",
 [("Diámetro de partícula (m)",.001),("Densidad de partícula (kg/m³)",2500),("Densidad de fluido (kg/m³)",1000),("Viscosidad (Pa s)",.001)],a.fluidizacion,["Archimedes","Re mínimo","Velocidad mínima (m/s)"]),
 "Intercambiador (efectividad-NTU)": ("Ingeniería de calor",r"NTU=\frac{UA}{C_{min}},\quad \dot Q=\varepsilon C_{min}(T_{h,i}-T_{c,i})",
 "Contracorriente ideal, capacidades térmicas constantes, sin cambio de fase.",
 [("U (W/m² K)",250),("Área (m²)",5),("Capacidad caliente (W/K)",2000),("Capacidad fría (W/K)",1500),("Entrada caliente (°C)",90),("Entrada fría (°C)",20)],a.ntu,["NTU","Efectividad","Calor (W)","Salida caliente (°C)","Salida fría (°C)"]),
 "Cinética de Arrhenius": ("Reactores homogéneos",r"k=k_{ref}\exp\left[\frac{E_a}{R}\left(\frac1{T_{ref}}-\frac1T\right)\right]",
 "Energía de activación constante; k conserva las unidades de kref.",
 [("k de referencia",.002),("Ea (kJ/mol)",50),("Temperatura de referencia (K)",298.15),("Temperatura (K)",330)],a.arrhenius,["Constante cinética"]),
 "Dimensionamiento CSTR y PFR": ("Reactores homogéneos",r"V_{CSTR}=\frac{QX}{k(1-X)},\quad V_{PFR}=-\frac Qk\ln(1-X)",
 "Primer orden irreversible, flujo volumétrico constante y operación isotérmica.",
 [("Caudal (L/s)",1),("k (1/s)",.02),("Conversión objetivo",.8)],a.volumen_reactores,["Volumen CSTR (L)","Volumen PFR (L)"]),
 "Destilación: Fenske": ("Termodinámica y separación",r"N_{min}=\frac{\ln[(x_D/(1-x_D))((1-x_B)/x_B)]}{\ln\alpha}",
 "Etapas teóricas mínimas a reflujo total, volatilidad relativa constante; no calcula una columna a reflujo finito.",
 [("Volatilidad relativa",2.4),("x destilado",.95),("x fondos",.05)],a.fenske,["Etapas mínimas teóricas"]),
 "Absorción: Kremser": ("Termodinámica y separación",r"A=\frac{L}{mG},\quad \frac{Y_{out}}{Y_{in}}=\frac1{\sum_{i=0}^{N}A^i}",
 "Solvente limpio, equilibrio lineal, caudales constantes en base libre de soluto; etapas ideales.",
 [("L (mol/s)",150),("G (mol/s)",100),("Pendiente m",1.2),("Y de entrada (mol/mol)",.1),("Etapas ideales (entero)",4)],a.absorcion,["Factor de absorción","Y de salida (mol/mol)","Fracción removida"]),
 "Presión de vapor: Antoine": ("Termodinámica y separación",r"\log_{10}P=A-\frac{B}{T+C}",
 "Constantes con presión en mmHg y T en °C. Ejemplo agua, aproximadamente 1–100 °C; verifica el rango de tus constantes.",
 [("Constante A",8.07131),("Constante B",1730.63),("Constante C",233.426),("Temperatura (°C)",80)],a.antoine,["Presión (mmHg)","Presión (kPa)"]),
 "Ecuación de Van der Waals": ("Termodinámica y separación",r"P=\frac{RT}{V_m-b}-\frac{a}{V_m^2},\quad Z=\frac{PV_m}{RT}",
 "Modelo de gas real; no selecciona fases ni comprueba estabilidad termodinámica.",
 [("Temperatura (K)",300),("Volumen molar (m³/mol)",.024),("a (Pa m⁶/mol²)",.364),("b (m³/mol)",.00004267)],a.van_der_waals,["Presión (Pa)","Factor de compresibilidad"]),
 "Titulación ácido fuerte/base fuerte": ("Química analítica",r"[H^+]-[OH^-]=\frac{C_aV_a-C_bV_b}{V_a+V_b},\quad K_w=10^{-14}",
 "Monoprótico, disolución ideal a 25 °C; volúmenes aditivos. Considera autoionización del agua.",
 [("Ácido (mol/L)",.1),("Volumen ácido (mL)",25),("Base (mol/L)",.1),("Volumen base (mL)",20)],a.titulacion_acido,["pH","Volumen de equivalencia (mL)"]),
 "Valor presente neto": ("Ingeniería de proyectos",r"VPN=-I_0+\sum_{t=1}^{n}\frac{F}{(1+i)^t}",
 "Flujo neto uniforme al fin de cada año. Moneda consistente; sin impuestos ni valor residual.",
 [("Inversión inicial (MXN)",100000),("Flujo anual neto (MXN)",30000),("Tasa anual (fracción)",.12),("Años (entero)",5)],a.vpn,["VPN (MXN)"]),
 "Propagación de incertidumbre": ("Química analítica",r"z=xy,\quad u_z=\sqrt{y^2u_x^2+x^2u_y^2}",
 "Producto de variables independientes, incertidumbres estándar; aproximación de primer orden.",
 [("x",2),("u(x)",.1),("y",3),("u(y)",.2)],a.incertidumbre_producto,["Producto","Incertidumbre estándar"]),
})


MODELOS.update({
 "Balance con reacción": ("Balances de materia y energía",r"F_A=F_{A0}(1-X),\quad F_B=F_{B0}+2F_{A0}X",
 "Reacción única A → 2B. Flujo molar estacionario, sin otras especies.",[("FA0 (mol/s)",10),("Conversión (fracción)",.5),("FB0 (mol/s)",2)],o.reaccion,["FA (mol/s)","FB (mol/s)","Flujo total (mol/s)"]),
 "Extracción líquido-líquido": ("Termodinámica y separación",r"E=\frac{KS/F}{1+KS/F}",
 "Una etapa ideal, fases inmiscibles, concentraciones diluidas y K en base másica.",[("Coeficiente de reparto K",2),("Relación solvente/alimentación",1)],o.extraccion,["Fracción extraída","Fracción remanente"]),
 "Adsorción: Langmuir": ("Termodinámica y separación",r"q=q_{max}\frac{KC}{1+KC}",
 "Monocapa en equilibrio, sitios equivalentes; no predice cinética.",[("qmax (mg/g)",100),("K (L/mg)",.1),("Concentración (mg/L)",10)],o.langmuir,["Carga (mg/g)","Cobertura"]),
 "Convección térmica": ("Ingeniería de calor",r"\dot Q=hA(T_s-T_f)",
 "Coeficiente convectivo dado, estado estacionario.",[("h (W/m² K)",25),("Área (m²)",2),("Superficie (°C)",80),("Fluido (°C)",20)],o.conveccion,["Potencia térmica (W)"]),
 "Dilución de soluciones": ("Química analítica",r"C_1V_1=C_2V_2",
 "Dilución sin reacción: no calcula neutralización ni pH.",[("Concentración inicial (mol/L)",1),("Volumen inicial (mL)",10),("Volumen final (mL)",100)],o.dilucion,["Concentración final (mol/L)","Moles de soluto"]),
 "Transferencia de masa: película": ("Fenómenos de transporte",r"J=k_c(C_s-C_b),\quad \dot n=JA",
 "Coeficiente de película conocido, transporte estacionario sin reacción.",[("Coeficiente (m/s)",.01),("Área (m²)",2),("C superficie (mol/m³)",5),("C seno (mol/m³)",1)],o.pelicula,["Flujo (mol/m² s)","Tasa (mol/s)"]),
})

NUMERICOS=["Interpolación Newton / Lagrange","Regresión lineal","Integración por trapecios"]
GRUPOS={}
for nombre,modelo in MODELOS.items():
    GRUPOS.setdefault(modelo[0],[]).append(nombre)
GRUPOS["Métodos numéricos"]=NUMERICOS
GRUPOS["Control de procesos"].append("Simulador PID")


def _numericos(nombre):
    teoria(nombre)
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
        vlag,vnew=e.lagrange(xs,ys,x),e.newton(xs,ys,x)
        if not min(xs)<=x<=max(xs):
            st.warning("Extrapolación: el resultado puede no ser confiable.")
        st.metric("Lagrange",f"{vlag:.9g}")
        st.metric("Newton",f"{vnew:.9g}")
        st.caption("Los dos métodos representan el mismo polinomio; puede haber diferencias de redondeo.")
        if len(xs)<=15:
            xx=[min(xs)+(max(xs)-min(xs))*i/100 for i in range(101)]
            curva(pd.DataFrame({"x":xx,"P(x)":[e.newton(xs,ys,z) for z in xx]}),"x","P(x)",(x,vnew))
        else:
            st.caption("Gráfica de interpolación limitada a 15 nodos por estabilidad numérica.")
        st.write(f"Diferencia absoluta entre métodos: {abs(vlag-vnew):.4g}.")
        exportar({"Método":["Lagrange","Newton"],"x":[x,x],"P(x)":[vlag,vnew]},"interpolacion")
    elif nombre=="Integración por trapecios":
        st.latex(r"I\approx\sum_i\frac{(x_{i+1}-x_i)(y_i+y_{i+1})}{2}")
        resultado=a.trapecio(xs,ys)
        st.metric("Integral aproximada",f"{resultado:.9g}")
        df=pd.DataFrame({"x":xs,"y":ys})
        st.area_chart(df.set_index("x"))
        exportar({"Integral":[resultado]},"integracion")
    else:
        st.latex(r"y=mx+b")
        m,b,r2=e.regresion_lineal(xs,ys)
        st.metric("Pendiente",f"{m:.9g}")
        st.metric("Intercepto",f"{b:.9g}")
        st.metric("R²",f"{r2:.6g}" if r2 is not None else "Indeterminado")
        df=pd.DataFrame({"x":xs,"Medido":ys,"Ajuste":[m*x+b for x in xs]})
        st.line_chart(df.sort_values("x").set_index("x"))
        df["Residuo"]=df["Medido"]-df["Ajuste"]
        st.caption("Residuos: diferencias entre medición y predicción.")
        st.bar_chart(df.set_index("x")["Residuo"])
        exportar(df,"regresion")


def teoria(nombre):
    concepto,lectura,_=GUIA[nombre]
    with st.expander("Aprende el concepto · ¿cómo funciona?"):
        st.markdown(concepto)
        st.markdown("**Cómo interpretar:** "+lectura)
        aplicacion,error=detalle(nombre)
        st.markdown("**Aplicación:** "+aplicacion)
        st.markdown("**Error común:** "+error)


def mostrar(nombre):
    if nombre=="Simulador PID":
        teoria(nombre)
        st.caption("Proceso lineal de primer orden, ganancia unitaria. PID ideal discreto, sin saturación ni ruido; derivada sobre la medición.")
        st.latex(r"\tau\dot y+y=u")
        cols=st.columns(2)
        entradas=[("Kp",1.),("Ki (1/s)",.3),("Kd (s)",0.),("Tau (s)",10.),("Consigna",1.),("Paso (s)",.2),("Duración (s)",60.)]
        vals=[]
        for i,(label,val) in enumerate(entradas):
            with cols[i%2]:
                vals.append(campo(label,val))
        df=pd.DataFrame(a.pid(*vals),columns=["Tiempo (s)","Consigna","Respuesta","Acción de control"])
        st.line_chart(df.set_index("Tiempo (s)")[["Consigna","Respuesta"]])
        st.line_chart(df.set_index("Tiempo (s)")[["Acción de control"]])
        st.metric("Respuesta final",f"{df['Respuesta'].iloc[-1]:.6g}")
        error=df["Consigna"].iloc[-1]-df["Respuesta"].iloc[-1]
        st.write(f"Error al final de la simulación: {error:.5g}. No implica que se haya alcanzado el estado estacionario.")
        exportar(df,"simulacion_pid")
        return
    if nombre in NUMERICOS:
        _numericos(nombre)
        return
    _,formula,nota,entradas,funcion,salidas=MODELOS[nombre]
    st.header(nombre)
    teoria(nombre)
    izquierda,derecha=st.columns([1,1.45],gap="large")
    with izquierda:
        with st.container(border=True):
            rotulo("01 / Parámetros")
            st.latex(formula)
            st.caption(nota)
            def restablecer():
                for i,(_,valor) in enumerate(entradas):
                    st.session_state[f"param_{nombre}_{i}"]=float(valor)
            st.button("Restablecer ejemplo",key="reset_"+nombre,on_click=restablecer,use_container_width=True)
            vals=[campo(label,valor,key=f"param_{nombre}_{i}") for i,(label,valor) in enumerate(entradas)]
    resultados=funcion(*vals)
    with derecha:
        with st.container(border=True):
            rotulo("02 / Resultados del modelo")
            metricas=st.columns(min(2,len(salidas)))
            for i,(label,valor) in enumerate(zip(salidas,resultados)):
                metricas[i%len(metricas)].metric(label,f"{valor:.8g}" if valor is not None else "Fase ausente")
            lectura(interpretar(nombre,vals,resultados) or GUIA[nombre][1])
            st.caption("Los valores se recalculan al modificar los parámetros.")
    tab_g,tab_m,tab_d=st.tabs(["Análisis gráfico","Modelo y procedimiento","Datos y exportación"])
    with tab_g:
        with st.container(border=True):
            rotulo("03 / Exploración paramétrica")
            sensibilidad(nombre,entradas,vals,funcion,salidas,resultados,GUIA[nombre][2])
        comparativa(nombre,vals)
    with tab_m:
        st.markdown("**1. Datos de entrada y unidades**")
        st.table(pd.DataFrame({"Variable":[i[0] for i in entradas],"Valor":vals}))
        st.markdown("**2. Modelo matemático y supuestos**")
        st.latex(formula)
        st.write(nota)
        st.markdown("**3. Resultados numéricos**")
        st.table(pd.DataFrame({"Variable":salidas,"Valor":[v if v is not None else "Fase ausente" for v in resultados]}))
        aplicacion,error=detalle(nombre)
        st.markdown("**Aplicación:** "+aplicacion)
        st.markdown("**Error frecuente:** "+error)
    with tab_d:
        exportar({"Variable":[i[0] for i in entradas]+salidas,
                  "Valor":vals+[v if v is not None else "Fase ausente" for v in resultados],
                  "Tipo":["Entrada"]*len(vals)+["Resultado"]*len(salidas)}, "openchem_resultados")
