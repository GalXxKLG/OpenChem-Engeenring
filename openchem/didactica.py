"""Contexto aplicado y gráficos específicos de modelos."""
import pandas as pd
import streamlit as st
from openchem import ingenieria as e, avanzados as a, operaciones as o

DETALLES={
"Gas ideal":("Estimar inventarios molares de gases diluidos en recipientes.","Usar °C o presión manométrica en PV=nRT."),
"Flujo en tuberías":("Evaluar pérdidas de energía en redes hidráulicas.","Confundir el factor de Darcy con el de Fanning (difieren por un factor cuatro)."),
"Calor sensible":("Estimar energía para calentar un lote de líquido.","Incluir una transición de fase sin añadir el calor latente."),
"Reactores":("Comparar configuraciones ideales para una reacción irreversible.","Usar el tiempo de residencia como tiempo de reacción para cualquier cinética sin revisar hipótesis."),
"Conversión de unidades":("Homogeneizar entradas de un balance o informe.","Aplicar solo un factor a temperaturas absolutas en °C o °F."),
"Balance de materia":("Mezclar alimentaciones de distinta concentración.","Promediar fracciones sin ponderar por caudal."),
"Mezcla adiabática":("Estimar temperatura de salida de un mezclador aislado.","Promediar temperaturas sin considerar F·Cp."),
"Lecho empacado (Ergun)":("Estimar pérdida de presión en un lecho catalítico fijo.","Usar velocidad intersticial en vez de superficial."),
"Conducción multicapa":("Comparar materiales y espesores aislantes.","Sumar conductividades en lugar de resistencias."),
"Intercambiador (DTML)":("Estimar carga térmica con temperaturas terminales conocidas.","Suponer que las temperaturas introducidas satisfacen por sí solas el balance energético."),
"Batch de segundo orden":("Estudiar agotamiento de reactivo en operación por lotes.","Introducir k de primer orden con unidades 1/s."),
"Batch reversible A ⇌ B":("Analizar conversión limitada por equilibrio.","Confundir equilibrio dinámico con ausencia de reacción."),
"Equilibrio ideal (Raoult)":("Calcular puntos de burbuja de mezclas aproximadamente ideales.","Intercambiar fracciones líquidas x y vapor y."),
"Equilibrio no ideal (Margules)":("Explorar desviaciones de idealidad líquido-vapor.","Interpretar gamma como fracción molar."),
"Separador flash binario":("Estimar partición de una alimentación en dos fases.","Suponer que K permanece constante al cambiar T o P."),
"Difusión (Fick)":("Estimar flujo de soluto en una película plana.","Confundir flujo por área con tasa molar total."),
"Respuesta de tanque":("Estudiar dinámica lineal de nivel ante perturbaciones.","Interpretar tau como el tiempo en que se llega exactamente al equilibrio."),
"Huella de carbono eléctrica":("Estimar emisiones indirectas asociadas a electricidad.","Comparar factores de emisión de distintos límites sin documentar su origen."),
"Potencia de bombeo":("Estimar potencia al eje para una altura manométrica dada.","Introducir eficiencia como 75 en lugar de 0.75."),
"Velocidad mínima de fluidización":("Estimar el inicio de fluidización de sólidos.","Usar la velocidad mínima como garantía de operación estable."),
"Intercambiador (efectividad-NTU)":("Estimar temperaturas de salida a partir de entradas y UA.","Confundir efectividad con eficiencia energética global."),
"Cinética de Arrhenius":("Comparar constantes cinéticas a varias temperaturas.","Mezclar Ea en kJ/mol con R en J/(mol K) sin conversión."),
"Dimensionamiento CSTR y PFR":("Comparar volumen ideal requerido para una conversión objetivo.","Introducir conversión de 80% como 80."),
"Destilación: Fenske":("Estimar el límite inferior de etapas de una columna.","Usar Nmin como número de platos de una operación real."),
"Absorción: Kremser":("Estudiar la remoción de un soluto gaseoso con solvente limpio.","Confundir fracción molar con relación molar en base libre de soluto."),
"Presión de vapor: Antoine":("Calcular presión de saturación en un intervalo conocido.","Mezclar constantes con unidades de presión o temperatura incompatibles."),
"Ecuación de Van der Waals":("Explorar efectos no ideales de gases.","Asumir que toda raíz o estado representa una fase estable."),
"Titulación ácido fuerte/base fuerte":("Estudiar curvas de neutralización ideal.","Suponer pH de equivalencia igual a 7 para ácidos débiles."),
"Valor presente neto":("Comparar escenarios simplificados de proyectos.","Mezclar tasa porcentual con tasa fraccional o periodos distintos."),
"Propagación de incertidumbre":("Evaluar incertidumbre de un resultado de laboratorio.","Confundir incertidumbre estándar con error máximo."),
"Interpolación Newton / Lagrange":("Estimar propiedades entre puntos tabulados.","Extrapolar polinomios de alto grado sin evaluar estabilidad."),
"Regresión lineal":("Ajustar curvas de calibración y tendencias de medición.","Concluir que R² alto prueba causalidad o ausencia de sesgo."),
"Integración por trapecios":("Integrar datos discretos de caudal o velocidad.","Ignorar intervalos no uniformes o el signo de las ordenadas."),
"Simulador PID":("Explorar el efecto de las ganancias sobre un proceso lineal.","Usar ganancias obtenidas en el modelo directamente en una planta."),
"Balance con reacción":("Calcular caudales molares tras una reacción conocida.","Confundir conservación de masa con conservación de moles."),
"Extracción líquido-líquido":("Estimar recuperación de soluto en una etapa ideal.","Usar una definición de K inversa a la del modelo."),
"Adsorción: Langmuir":("Estimar carga de soluto en adsorbentes en equilibrio.","Interpretar la isoterma como una ley de velocidad."),
"Convección térmica":("Estimar calor intercambiado con un fluido.","Tratar h como una propiedad constante para cualquier geometría."),
"Dilución de soluciones":("Preparar soluciones de concentración conocida.","Confundir volumen de solvente agregado con volumen final."),
"Transferencia de masa: película":("Estimar tasa de transporte a través de una película.","Usar concentraciones de distinta base o unidades."),
}

def detalle(nombre):
    return DETALLES[nombre]

def comparativa(nombre,v):
    """Gráficas específicas con magnitudes homogéneas. No mezclan unidades."""
    df=None;x=None;titulo=None;nota=None
    if nombre in ("Equilibrio ideal (Raoult)","Equilibrio no ideal (Margules)"):
        xs=[i/100 for i in range(101)]
        ys=[(e.raoult(z,*v[1:]) if nombre.startswith("Equilibrio ideal") else e.margules(z,*v[1:]))[-1] for z in xs]
        x="x1 líquido";df=pd.DataFrame({x:xs,"y1 vapor":ys,"Diagonal y=x":xs})
        titulo="Diagrama de equilibrio x–y";nota="La separación respecto a la diagonal indica enriquecimiento o empobrecimiento del vapor. A temperatura fija."
    elif nombre=="Batch reversible A ⇌ B":
        ts=[max(v[4],1)*i/100 for i in range(101)]
        ab=[e.batch_reversible(*v[:4],t) for t in ts]
        x="Tiempo (s)";df=pd.DataFrame({x:ts,"CA (mol/L)":[z[0] for z in ab],"CB (mol/L)":[z[1] for z in ab]})
        titulo="Evolución de las especies";nota="La suma CA + CB permanece constante bajo la estequiometría del modelo."
    elif nombre=="Dimensionamiento CSTR y PFR":
        xs=[.98*i/100 for i in range(101)];vv=[a.volumen_reactores(*v[:2],z) for z in xs]
        x="Conversión";df=pd.DataFrame({x:xs,"CSTR (L)":[z[0] for z in vv],"PFR (L)":[z[1] for z in vv]})
        titulo="Comparación de volúmenes";nota="A mayor conversión aumenta el volumen; se excluye X=1, donde el modelo diverge."
    elif nombre=="Lecho empacado (Ergun)":
        xs=[max(v[2]*2,.001)*i/100 for i in range(101)]
        vv=[e.ergun(v[0],v[1],z,*v[3:]) for z in xs]
        x="Velocidad superficial (m/s)";df=pd.DataFrame({x:xs,"Viscoso (Pa)":[z[0] for z in vv],"Inercial (Pa)":[z[1] for z in vv],"Total (Pa)":[sum(z) for z in vv]})
        titulo="Contribuciones a la pérdida de presión";nota="La parte viscosa crece linealmente; la inercial, cuadráticamente. Solo lecho fijo."
    elif nombre=="Titulación ácido fuerte/base fuerte":
        eq=v[0]*v[1]/v[2]
        xs=sorted(set([2*eq*i/200 for i in range(201)]+[v[3]]))
        x="Volumen base (mL)";df=pd.DataFrame({x:xs,"pH":[a.titulacion_acido(*v[:3],z)[0] for z in xs]})
        titulo="Curva de titulación";nota=f"Equivalencia teórica: {eq:.5g} mL, pH 7 a 25 °C en este modelo."
    elif nombre=="Intercambiador (efectividad-NTU)":
        xs=[max(v[1]*2,.001)*(i+1)/101 for i in range(101)]
        vv=[a.ntu(v[0],z,*v[2:]) for z in xs]
        x="Área (m²)";df=pd.DataFrame({x:xs,"Salida caliente (°C)":[z[3] for z in vv],"Salida fría (°C)":[z[4] for z in vv]})
        titulo="Temperaturas de salida según área";nota="Se mantienen constantes las capacidades térmicas y las temperaturas de entrada."
    if df is not None:
        with st.container(border=True):
            st.markdown("**"+titulo+"**")
            st.line_chart(df.set_index(x),height=300)
            st.caption(nota)
            st.download_button("Descargar comparativa CSV",df.to_csv(index=False).encode("utf-8-sig"),file_name="openchem_comparativa.csv",mime="text/csv",key="comparativa_"+nombre)
