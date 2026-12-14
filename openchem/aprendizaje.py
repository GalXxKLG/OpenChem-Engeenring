"""Explicaciones didácticas e interpretación física de los modelos."""
# Concepto, interpretación, índice de variable para el barrido predeterminado.
GUIA = {
"Gas ideal": ("La presión resulta de las colisiones de las moléculas con las paredes. R conecta las escalas macroscópica y molar.", "A T y V constantes, n aumenta proporcionalmente con P; a P y V constantes, una temperatura mayor implica menos moles.", 0),
"Flujo en tuberías": ("Reynolds compara fuerzas inerciales con viscosas. Darcy-Weisbach cuantifica la energía mecánica disipada por fricción.", "La caída de presión es positiva en la dirección del flujo. En régimen laminar domina la viscosidad; en turbulento también importa la rugosidad.", 2),
"Calor sensible": ("Cp es la energía por unidad de masa requerida para elevar un grado la temperatura sin cambio de fase.", "Q positivo significa calor añadido al sistema; Q negativo, calor retirado. El calor sensible no incluye calor latente.", 3),
"Reactores": ("En un Batch se sigue la concentración en el tiempo; en un CSTR ideal la mezcla es uniforme y en un PFR cambia a lo largo del reactor.", "A igual tiempo de residencia y k positivo, el PFR alcanza mayor conversión que el CSTR para esta reacción de primer orden.", 2),
"Conversión de unidades": ("Una conversión cambia la representación numérica de una magnitud, no su valor físico. Las temperaturas requieren desplazamientos de escala.", "La pendiente indica el factor de conversión; un intercepto distinto de cero es normal para escalas de temperatura.", 0),
"Balance de materia": ("En estado estacionario y sin reacción, la masa que entra es igual a la que sale. El balance de componente pondera por caudales.", "La fracción de salida queda entre las dos fracciones de entrada; la corriente de mayor caudal tiene mayor influencia.", 2),
"Mezcla adiabática": ("La energía cedida por la corriente caliente es absorbida por la fría. F·Cp mide la capacidad de transporte de calor.", "La temperatura queda entre ambas entradas; se aproxima a la corriente con mayor F·Cp.", 3),
"Lecho empacado (Ergun)": ("La ecuación combina un término viscoso proporcional a la velocidad y otro inercial proporcional a su cuadrado.", "Si domina el término inercial, aumentar velocidad tiene un costo de bombeo creciente. Una porosidad menor eleva mucho la resistencia.", 2),
"Conducción multicapa": ("Las resistencias térmicas de las capas se suman en serie, como resistencias eléctricas. Un material aislante tiene k pequeño.", "El signo de Q indica la dirección del calor. La capa con mayor resistencia controla gran parte de la caída térmica.", 3),
"Intercambiador (DTML)": ("La diferencia de temperatura cambia a lo largo del intercambiador. La media logarítmica representa esa fuerza impulsora.", "Con U y temperaturas terminales fijas, duplicar el área duplica la potencia calculada. Comprueba que las temperaturas satisfagan los balances de cada corriente.", 1),
"Batch de segundo orden": ("La velocidad de reacción es proporcional a CA al cuadrado, no a CA como en primer orden.", "Al agotarse el reactivo, la reacción se ralentiza; CA se acerca a cero sin llegar exactamente en tiempo finito.", 2),
"Batch reversible A ⇌ B": ("Las reacciones directa e inversa ocurren simultáneamente. En equilibrio sus velocidades son iguales, no necesariamente cero.", "Las concentraciones se acercan al equilibrio y su suma se conserva por estequiometría 1:1.", 4),
"Equilibrio ideal (Raoult)": ("La presión parcial de cada especie es su fracción líquida multiplicada por la presión de saturación del componente puro.", "Si y1 supera x1, el vapor se enriquece en el componente 1. Es el principio de la destilación.", 0),
"Equilibrio no ideal (Margules)": ("Los coeficientes de actividad corrigen las interacciones moleculares que la ley ideal de Raoult ignora.", "Gamma mayor que 1 indica desviación positiva de idealidad para esa especie; gamma menor que 1 indica desviación negativa.", 0),
"Separador flash binario": ("Un flash separa una alimentación en fases líquida y vapor de equilibrio. Los valores K relacionan yi con xi.", "Beta=0 representa solo líquido y beta=1 solo vapor; un valor intermedio indica coexistencia de fases.", 0),
"Difusión (Fick)": ("El gradiente de concentración impulsa el transporte molecular. La difusividad depende de las especies y el medio.", "Un flujo positivo apunta de C1 a C2; negativo indica dirección inversa. A mayor espesor, menor flujo en este modelo.", 3),
"Respuesta de tanque": ("Una constante de tiempo mide la rapidez de un sistema de primer orden. Tras una tau se recorre aproximadamente 63.2% del cambio final.", "El nivel se aproxima asintóticamente al nuevo estado estacionario.", 3),
"Huella de carbono eléctrica": ("Un factor de emisión convierte consumo eléctrico en emisiones indirectas equivalentes de gases de efecto invernadero.", "La intensidad divide las emisiones por la producción. No incluye otras etapas del ciclo de vida ni garantiza comparabilidad entre estudios.", 0),
"Potencia de bombeo": ("La bomba suministra energía mecánica al fluido. La altura representa energía por unidad de peso.", "La potencia al eje supera o iguala la hidráulica. Su diferencia es una pérdida mecánica, no el consumo eléctrico completo.", 0),
"Velocidad mínima de fluidización": ("Al aumentar el flujo, el arrastre soporta el peso aparente del lecho y comienza la fluidización.", "La velocidad calculada estima el inicio, no un punto seguro de operación; a velocidades mayores puede haber expansión o arrastre.", 0),
"Intercambiador (efectividad-NTU)": ("NTU mide el tamaño térmico respecto a la corriente de menor capacidad. La efectividad compara calor real con el máximo posible.", "La efectividad está entre 0 y 1; aumentar UA mejora el intercambio con rendimientos decrecientes.", 1),
"Cinética de Arrhenius": ("La energía de activación caracteriza la sensibilidad de la constante cinética a la temperatura absoluta.", "Si Ea es positiva, k crece al elevar T. El modelo no considera desactivación ni cambios de mecanismo.", 3),
"Dimensionamiento CSTR y PFR": ("Se aplica el balance molar a una reacción de primer orden con caudal volumétrico constante.", "Para conversión positiva, el CSTR requiere mayor volumen que el PFR ideal. Ambos volúmenes crecen al acercarse a conversión completa.", 2),
"Destilación: Fenske": ("La volatilidad relativa determina la facilidad de separar dos componentes por equilibrio líquido-vapor.", "Nmin es una cota inferior a reflujo total, no el número real de platos a reflujo finito.", 0),
"Absorción: Kremser": ("El factor A compara la capacidad del solvente con la tendencia del soluto a permanecer en el gas.", "Más solvente o más etapas reducen la concentración de salida bajo las hipótesis de Kremser.", 0),
"Presión de vapor: Antoine": ("La presión de saturación corresponde al equilibrio líquido-vapor de una sustancia pura.", "La presión aumenta con la temperatura para B positivo. No extrapoles fuera del rango de las constantes.", 3),
"Ecuación de Van der Waals": ("a representa atracciones moleculares y b corrige el volumen excluido por las moléculas.", "Z=1 corresponde al límite ideal; desviaciones de Z reflejan interacciones y volumen molecular. La ecuación no identifica una fase estable.", 1),
"Titulación ácido fuerte/base fuerte": ("La neutralización consume H+ y OH− en proporción 1:1. El volumen de equivalencia se obtiene del balance de moles.", "Antes de equivalencia domina el ácido, después la base; a equivalencia ideal y 25 °C el pH es 7.", 3),
"Valor presente neto": ("El descuento traduce flujos futuros a valor presente usando una tasa por periodo.", "VPN positivo significa que el escenario supera la tasa supuesta; negativo indica lo contrario. No sustituye un estudio de riesgo.", 2),
"Propagación de incertidumbre": ("Las derivadas parciales transforman incertidumbres de medición en incertidumbre del resultado.", "La incertidumbre estándar no es un límite garantizado. Si las entradas están correlacionadas debe incluirse covarianza.", 1),
"Interpolación Newton / Lagrange": ("Ambos métodos construyen el mismo polinomio que pasa por los datos con abscisas distintas.", "Coincidir en los nodos no garantiza precisión entre ellos; evita extrapolación y grados excesivos.", 0),
"Regresión lineal": ("Mínimos cuadrados minimiza la suma de residuos al cuadrado. A diferencia de interpolar, no exige pasar por cada punto.", "La pendiente representa el cambio por unidad de x; R² mide ajuste, no causalidad. Revisa residuos.", 0),
"Integración por trapecios": ("Cada par de datos forma un trapecio que aproxima el área bajo la curva.", "El resultado es un área con signo y unidades de x por y. Una malla más fina suele mejorar la aproximación si la función es suave.", 0),
"Simulador PID": ("La parte proporcional responde al error, la integral acumula error y la derivativa amortigua cambios en la medición.", "Observa sobreimpulso, error estacionario y oscilaciones. El modelo ideal no incluye saturación del actuador.", 0),
"Balance con reacción": ("El avance de reacción vincula consumo y formación de especies por estequiometría. Aquí A → 2B.", "El flujo molar total puede cambiar aunque se conserve la masa; no confundir flujo molar con flujo másico.", 1),
"Extracción líquido-líquido": ("El coeficiente de reparto relaciona la concentración del soluto en el solvente y el refinado en equilibrio.", "Aumentar la relación solvente/alimentación mejora la extracción; el modelo supone fases inmiscibles y soluto diluido.", 1),
"Adsorción: Langmuir": ("Un número finito de sitios equivalentes adsorbe soluto hasta formar una monocapa.", "La carga aumenta con concentración y se acerca a qmax; K mayor representa afinidad mayor.", 2),
"Convección térmica": ("La ley de enfriamiento de Newton relaciona flujo de calor con la diferencia entre superficie y fluido.", "El signo marca la dirección del calor; h depende del flujo y no es una propiedad fija del material.", 2),
"Dilución de soluciones": ("Al diluir, los moles de soluto permanecen constantes si no hay reacción ni pérdidas.", "El volumen final debe ser al menos el inicial; para diluciones ideales la concentración disminuye inversamente con el volumen.", 2),
"Transferencia de masa: película": ("Una película límite representa la resistencia al transporte de materia entre una superficie y el seno del fluido.", "El flujo cambia de signo si se invierte la fuerza impulsora de concentración.", 2),
}

def interpretar(nombre, valores, resultados):
    """Frases numéricas que no mezclan unidades ni suponen datos no disponibles."""
    r=resultados
    if nombre=="Balance de materia":
        return f"Salen {r[0]:.5g} kg/h y la corriente contiene {r[1]*100:.3g}% en masa del componente."
    if nombre=="Mezcla adiabática":
        return f"El equilibrio térmico de las corrientes se estima en {r[0]:.5g} °C."
    if nombre=="Lecho empacado (Ergun)":
        return ("Predomina la contribución inercial." if r[1]>r[0] else "Predomina o iguala la contribución viscosa.")+f" La caída total es {r[2]:.5g} Pa."
    if nombre=="Batch reversible A ⇌ B":
        return f"CA + CB = {sum(r):.5g} mol/L; se conserva la suma inicial."
    if nombre in ("Equilibrio ideal (Raoult)","Equilibrio no ideal (Margules)"):
        y=r[-1];x=valores[0]
        return f"y1 = {y:.5g}; el vapor " + ("se enriquece en el componente 1." if y>x+1e-9 else "se empobrece en el componente 1." if y<x-1e-9 else "tiene la misma composición del componente 1 que el líquido.")
    if nombre=="Separador flash binario":
        return f"Se vaporiza {r[0]*100:.3g}% de la alimentación molar."
    if nombre=="Intercambiador (efectividad-NTU)":
        return f"Se aprovecha {r[1]*100:.3g}% del máximo calor teórico entre las entradas."
    if nombre=="Titulación ácido fuerte/base fuerte":
        return f"pH = {r[0]:.4g}; medio "+("ácido." if r[0]<7-1e-8 else "básico." if r[0]>7+1e-8 else "neutro en el modelo.")
    if nombre=="Valor presente neto":
        return f"VPN = {r[0]:,.2f} MXN: "+("positivo bajo los supuestos." if r[0]>0 else "negativo bajo los supuestos." if r[0]<0 else "igual a cero.")
    if nombre=="Respuesta de tanque":
        return f"El nivel final de equilibrio sería {valores[0]+valores[1]:.5g} m; en el instante solicitado es {r[0]:.5g} m."
    if nombre=="Potencia de bombeo":
        return f"La diferencia entre potencia al eje e hidráulica es {r[1]-r[0]:.5g} W."
    if nombre=="Dimensionalmente no aplicable":
        return ""
    if nombre=="Extracción líquido-líquido":
        return f"El solvente retira {100*r[0]:.4g}% del soluto inicialmente presente."
    if nombre=="Balance con reacción":
        return f"El flujo total de salida es {r[2]:.5g} mol/s."
    return ""
