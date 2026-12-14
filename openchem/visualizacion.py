"""Barridos de sensibilidad reproducibles y gráficos con unidades."""
from math import isfinite
import pandas as pd
import streamlit as st
import altair as alt

def barrido(funcion, valores, indice, salida, minimo, maximo, puntos=81):
    """Evalúa un parámetro manteniendo los demás fijos. Omite estados inválidos."""
    filas=[]
    for i in range(puntos):
        x=minimo+(maximo-minimo)*i/(puntos-1)
        v=list(valores);v[indice]=x
        try:
            y=funcion(*v)[salida]
            if y is not None and isfinite(y):
                filas.append((x,float(y)))
            else:
                filas.append((x,None))
        except (ValueError,OverflowError,ZeroDivisionError):
            filas.append((x,None))
    return filas

def curva(df,x,y,actual=None):
    # Conserva los huecos como segmentos separados, evitando unir estados inválidos.
    datos=df.copy()
    datos["segmento"]=datos[y].isna().cumsum().astype(str)
    datos=datos.dropna(subset=[y])
    if datos.empty:
        st.caption("No hay estados válidos en el intervalo elegido.")
        return
    graf=alt.Chart(datos).mark_line(color="#168475",strokeWidth=2.6).encode(
        x=alt.X(x+":Q",title=x,scale=alt.Scale(zero=False)),
        y=alt.Y(y+":Q",title=y,scale=alt.Scale(zero=False)),
        detail="segmento:N",tooltip=[alt.Tooltip(x+":Q",format=".6g"),alt.Tooltip(y+":Q",format=".6g")])
    puntos=alt.Chart(datos).mark_circle(color="#168475",opacity=.13,size=22).encode(x=x+":Q",y=y+":Q",tooltip=[x+":Q",y+":Q"])
    if actual is not None and actual[1] is not None:
        marca=alt.Chart(pd.DataFrame({x:[actual[0]],y:[actual[1]]})).mark_circle(color="#DB7F3A",size=95).encode(x=x+":Q",y=y+":Q",tooltip=[x+":Q",y+":Q"])
        graf=graf+puntos+marca
    else:
        graf=graf+puntos
    st.altair_chart(graf.properties(height=320).configure_axis(labelFontSize=12,titleFontSize=12,gridColor="#dce6e8",gridOpacity=.65).configure_view(stroke=None).interactive(),use_container_width=True)

def sensibilidad(nombre, entradas, valores, funcion, salidas, resultados, indice=0):
    st.markdown("**Explorador de sensibilidad**")
    st.caption("Modifica una variable a la vez. Los demás datos permanecen constantes; el punto naranja representa tu cálculo actual.")
    etiquetas=[v[0] for v in entradas]
    a,b=st.columns(2)
    i=a.selectbox("Variable independiente",range(len(etiquetas)),index=min(indice,len(etiquetas)-1),format_func=lambda j:etiquetas[j],key="sx_"+nombre)
    j=b.selectbox("Resultado a graficar",range(len(salidas)),format_func=lambda j:salidas[j],key="sy_"+nombre)
    v=valores[i]
    delta=abs(v)*.5 or 1.
    lo,hi=v-delta,v+delta
    if "fracción" in etiquetas[i].lower() and 0<=v<=1:
        lo,hi=0.,1.
    # Integer-valued variables receive discrete samples instead of a misleading continuous sweep.
    entero="entero" in etiquetas[i].lower()
    if entero:
        lo=max(1.,float(int(lo)));hi=max(lo+1,float(int(hi)))
    c,d=st.columns(2)
    lo=c.number_input("Desde",value=float(lo),format="%.8g",key=f"lo_{nombre}_{i}")
    hi=d.number_input("Hasta",value=float(hi),format="%.8g",key=f"hi_{nombre}_{i}")
    if hi<=lo:
        st.caption("El límite superior debe ser mayor que el inferior.")
        return
    if entero:
        from math import ceil,floor
        if floor(hi)-ceil(lo)>500:
            st.caption("Selecciona un intervalo de hasta 500 enteros.")
            return
        xs=range(ceil(lo),floor(hi)+1)
        filas=[]
        for x in xs:
            vals=list(valores);vals[i]=x
            try:
                y=funcion(*vals)[j]
                filas.append((x,y if y is not None and isfinite(y) else None))
            except (ValueError,OverflowError,ZeroDivisionError):
                filas.append((x,None))
    else:
        filas=barrido(funcion,valores,i,j,lo,hi)
    if not filas:
        st.caption("No hay valores para graficar.")
        return
    # Rename x when input/output labels happen to coincide.
    x=etiquetas[i]
    y=salidas[j] if salidas[j]!=x else salidas[j]+" (resultado)"
    df=pd.DataFrame(filas,columns=[x,y])
    curva(df,x,y,(v,resultados[j]))
    if df[y].isna().any():
        st.caption("Se omiten estados fuera de las condiciones del modelo.")
    if df[y].notna().any():
        validos=df[y].dropna()
        st.caption(f"Intervalo de resultados válidos: {validos.min():.5g} a {validos.max():.5g}. Son predicciones del modelo, no datos medidos.")
    st.download_button("Descargar curva CSV",df.to_csv(index=False).encode("utf-8-sig"),file_name="openchem_curva.csv",mime="text/csv",key="curva_"+nombre)
