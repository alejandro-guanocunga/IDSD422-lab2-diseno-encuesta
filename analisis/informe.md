# De la encuesta a los gráficos: clasifica, tabula y describe tus datos

**Trabajo en grupo · Proyecto integrador RetailAndina · Avance del Hito 2**

Escuela Politécnica Nacional · Facultad de Ingeniería de Sistemas · Carrera de Ciencia de Datos e Inteligencia Artificial

**Asignatura:** IDSD422 — Estadística y Programación para Ciencia de Datos I · **Período:** 2026-B · **Docente:** Christian Suárez

**Equipo 7:** Jeriel López, Alejandro Guanocunga · **Fecha:** 30/12/2026

**Repositorio:** github.com/alejandro-guanocunga/IDSD422-lab2-diseno-encuesta

**Datos:** plantillas/encuesta_respuestas.csv · **Código:** analisis/analisis_grafico.py · **Figuras:** analisis/figuras/

> «Primero clasifico la variable; después elijo el gráfico.»

**Pregunta del equipo:** ¿qué dicen los datos de nuestra encuesta sobre la satisfacción y los beneficios que valoran los clientes de RetailAndina, y qué límites tiene esa evidencia?

## 1. Datos y verificación

El archivo plantillas/encuesta_respuestas.csv tiene **94 filas y 27 columnas**. De las 94 respuestas, **34 son reales (36.2 %)** y **60 son simuladas (63.8 %)**; estas últimas se generaron con código y están identificadas en la columna origen. El archivo ya viene anonimizado y no incluye nombres, correos ni teléfonos.

Los tipos de dato son coherentes con el cuestionario: 23 columnas son enteras (int64), tres son de texto (respuesta_id, origen y p7_beneficio) y p7_otro_texto se cargó como float64. **No hay faltantes en las preguntas obligatorias**; p7_otro_texto tiene 94 valores nulos porque nadie escribió una respuesta abierta en P7. Las categorías observadas respetan los códigos del cuestionario: p1_edad va de 1 a 6, p2, p4, p5 y p8 van de 1 a 5, p3 va de 1 a 4 (la opción 0 ya fue excluida del archivo) y las columnas de p6 son 0/1. También se verificó que los porcentajes de origen suman 100 %.

Para obtener una variable numérica que resumiera la satisfacción, construimos el **índice de satisfacción**: el promedio de los cinco ítems de P5 (atención, precios, variedad, limpieza y comodidad) para cada encuestado. El índice va de 1.0 a 5.0 y se interpreta como una variable numérica continua, aunque nace de una escala ordinal Likert.

**Límite que impone esta composición:** como 60 de 94 filas son simuladas y la recolección real fue por conveniencia, los resultados describen a la muestra del equipo y no permiten generalizar a toda la población de clientes de RetailAndina.

## 2. Clasificación de variables

| Variable(s) | Tipo | Justificación | Gráfico adecuado / a evitar |
|---|---|---|---|
| respuesta_id | Identificador (texto) | Código secuencial anónimo; no mide una característica | No se grafica |
| origen | Categórica nominal binaria | Indica si la fila es real o simulada; no tiene orden | Barras; pastel aceptable solo como proporción de 2 categorías |
| p1_edad | Categórica ordinal | Seis rangos de edad con orden natural | Barras ordenadas; evitar pastel (6 categorías) |
| p2_prob_inscripcion | Categórica ordinal (Likert) | Probabilidad de inscribirse en escala de 1 a 5 con orden | Barras ordenadas respetando la escala; evitar pastel |
| p3_frecuencia | Categórica ordinal | Frecuencia mensual de compra en cuatro tramos ordenados | Barras ordenadas; no tratarla como numérica continua |
| p4_gasto | Categórica ordinal con categoría especial | Tramos de gasto ordenados 1–4; el código 5 es “Prefiero no responder” | Barras ordenadas separando “No responde”; no promediar |
| p5_atencion, p5_precios, p5_variedad, p5_limpieza, p5_comodidad | Categóricas ordinales (Likert 1–5) | Cinco aspectos de satisfacción con la misma escala | Barras ordenadas por aspecto; evitar pastel (5 categorías) |
| p6_abarrotes, p6_lacteos, p6_carnicos, p6_frutas_vegetales, p6_bebidas, p6_limpieza_aseo, p6_cuidado_personal, p6_otro | Binarias (0/1) | Selección múltiple: una columna por opción marcada | Barras horizontales de % que marcó cada opción; los % no suman 100 |
| p7_beneficio | Categórica nominal | Beneficio preferido entre opciones sin orden | Barras horizontales ordenadas por magnitud; pastel solo con 2–4 categorías y mensaje de proporción |
| p7_otro_texto | Texto libre | Respuesta abierta al elegir “Otro”; está vacía en las 94 filas | No se grafica; se reporta como no utilizada |
| p8_descuentos, p8_puntos, p8_2x1, p8_cupones, p8_entrega_domicilio, p8_ofertas_personalizadas | Categóricas ordinales (Likert 1–5) | Importancia de seis beneficios en escala ordenada | Barras ordenadas o promedio por beneficio; evitar pastel |
| indice_satisfaccion (derivada) | Numérica continua | Promedio de los cinco ítems de P5; varía de 1.0 a 5.0 en pasos de 0.2 | Puntos, histograma, densidad, percentiles y cuartiles |

Las variables de P5, P6 y P8 se agruparon en la tabla porque comparten escala y tratamiento; entre todas cubren las 27 columnas originales del archivo, además del índice derivado. La regla que seguimos fue clasificar primero y después elegir el gráfico: por eso las escalas ordinales van en barras ordenadas y no en pastel, y la variable numérica va con puntos, histograma y densidad.

## 3. Tablas de frecuencia e intervalos de clase

**Tabla 1. Origen de las respuestas (N = 94).**

| Origen | f | f relativa | % |
|---|---:|---:|---:|
| Simulada | 60 | 0.6383 | 63.8 |
| Real | 34 | 0.3617 | 36.2 |
| Total | 94 | 1.0000 | 100.0 |

**Tabla 2. Beneficio que valoraría más (P7, nominal, ordenado por magnitud).**

| Beneficio | f | f relativa | % |
|---|---:|---:|---:|
| Descuentos directos | 33 | 0.3511 | 35.1 |
| Productos 2x1 | 22 | 0.2340 | 23.4 |
| Otro | 15 | 0.1596 | 16.0 |
| Acumulación de puntos | 9 | 0.0957 | 9.6 |
| Ninguno | 8 | 0.0851 | 8.5 |
| Cupones de regalo | 7 | 0.0745 | 7.4 |
| Total | 94 | 1.0000 | 100.0 |

**Tabla 3. Probabilidad de inscribirse en el programa (P2, ordinal).**

| Nivel | f | f relativa | % | F acumulada | % acumulado |
|---|---:|---:|---:|---:|---:|
| 1. Nada probable | 12 | 0.1277 | 12.8 | 12 | 12.8 |
| 2. Poco probable | 29 | 0.3085 | 30.9 | 41 | 43.6 |
| 3. Neutral | 21 | 0.2234 | 22.3 | 62 | 66.0 |
| 4. Probable | 20 | 0.2128 | 21.3 | 82 | 87.2 |
| 5. Muy probable | 12 | 0.1277 | 12.8 | 94 | 100.0 |
| Total | 94 | 1.0000 | 100.0 | — | — |

**Tabla 4. Índice de satisfacción: intervalos de clase con amplitud constante de 0.4 y convención [a, b).**

| Intervalo | Marca de clase | f | f relativa | % | F acumulada |
|---|---:|---:|---:|---:|---:|
| [1.0, 1.4) | 1.2 | 7 | 0.0745 | 7.4 | 7 |
| [1.4, 1.8) | 1.6 | 2 | 0.0213 | 2.1 | 9 |
| [1.8, 2.2) | 2.0 | 6 | 0.0638 | 6.4 | 15 |
| [2.2, 2.6) | 2.4 | 11 | 0.1170 | 11.7 | 26 |
| [2.6, 3.0) | 2.8 | 15 | 0.1596 | 16.0 | 41 |
| [3.0, 3.4) | 3.2 | 34 | 0.3617 | 36.2 | 75 |
| [3.4, 3.8) | 3.6 | 9 | 0.0957 | 9.6 | 84 |
| [3.8, 4.2) | 4.0 | 7 | 0.0745 | 7.4 | 91 |
| [4.2, 4.6) | 4.4 | 3 | 0.0319 | 3.2 | 94 |
| [4.6, 5.0) | 4.8 | 0 | 0.0000 | 0.0 | 94 |
| Total | — | 94 | 1.0000 | 100.0 | — |

Las frecuencias absolutas suman 94 en las cuatro tablas y, antes de redondear, las relativas suman 1.0000; como los valores se muestran con pocos decimales, la suma visible en la Tabla 3 puede variar en una décima. El último intervalo de la Tabla 4 queda vacío porque el valor máximo observado es 4.4; se mantiene para cubrir completa la escala teórica de 1 a 5. El script también imprime las tablas de P1, P4–P6 y P8: por ejemplo, los productos más marcados en P6 son limpieza y aseo (61.7 %) y lácteos (57.4 %), y en P8 los promedios más altos son 2x1 (3.45) y descuentos directos (3.34) sobre 5.

## 4. Gráficos e interpretación

![Figura 1. Beneficio que los encuestados valorarían más (n = 94).](figuras/fig1_barras_beneficio.png)

*Figura 1. Beneficio que los encuestados valorarían más (n = 94).*

![Figura 2. Disposición a inscribirse en el programa de fidelización (n = 94).](figuras/fig2_barras_ordinal_inscripcion.png)

*Figura 2. Disposición a inscribirse en el programa de fidelización (n = 94).*

Descuentos directos lidera con 33 personas (35.1 %), seguido de productos 2x1 con 22 (23.4 %); entre ambos reúnen 58.5 % de las preferencias. Acumulación de puntos (9.6 %) y cupones de regalo (7.4 %) quedan atrás. Las categorías “Otro” (16.0 %) y “Ninguno” (8.5 %) aparecen solo en filas simuladas, un detalle que conviene revisar antes de usar P7 como conclusión firme.

La escala ordenada muestra que 41 de 94 encuestados (43.6 %) se ubican en nada o poco probable, frente a 32 (34.0 %) que se declaran probables o muy probables; 21 (22.3 %) quedan neutrales. En las 34 respuestas reales la intención es todavía menor: 19 (55.9 %) están en los dos niveles bajos y solo 6 (17.6 %) en los dos altos. No usamos pastel porque hay cinco categorías y el orden de la escala se lee mejor en barras.

![Figura 3. Índice de satisfacción de cada encuestado (n = 94), con jitter reproducible.](figuras/fig3_puntos_satisfaccion.png)

*Figura 3. Índice de satisfacción de cada encuestado (n = 94), con jitter reproducible.*

Cada punto representa a un encuestado; el jitter con semilla 42 solo separa los puntos superpuestos. La mediana es 3.00 y la mayoría se concentra entre 2.4 y 3.4, pero hay 4 personas en 1.00 y 2 en 4.40: la satisfacción no es homogénea aunque el promedio sea 2.86. En las respuestas reales hay 7 personas con índice entre 1.0 y 1.2, un grupo crítico que un gráfico de promedios ocultaría.

![Figura 4. Comparación de histogramas con 10, 20 y 40 intervalos y los mismos límites (1.0 a 5.0).](figuras/fig4_histogramas_comparados.png)

*Figura 4. Comparación de histogramas con 10, 20 y 40 intervalos y los mismos límites (1.0 a 5.0).*

Con los mismos límites, 10 intervalos dejan un solo bin vacío (el último) y un máximo de 34 personas en [3.0, 3.4); 20 intervalos fragmentan los conteos (6 bins vacíos, máximo 18) y 40 intervalos producen 23 bins vacíos y ruido. Por eso elegimos **10 intervalos**: 9.4 personas por bin en promedio, amplitud 0.4 y una forma que se lee sin huecos artificiales. Las fórmulas de Sturges (≈ 8 intervalos) y Freedman–Diaconis (≈ 8 intervalos) apuntan en la misma dirección, pero la decisión se tomó mirando los conteos.

**Tabla 5. Comparación de las tres elecciones de bins con los mismos límites (1.0–5.0).**

| Bins | Amplitud | Bins vacíos | Máximo f | Promedio por bin |
|---:|---:|---:|---:|---:|
| 10 (elegido) | 0.4 | 1 | 34 | 9.40 |
| 20 | 0.2 | 6 | 18 | 4.70 |
| 40 | 0.1 | 23 | 18 | 2.35 |

![Figura 5. Histograma elegido (10 intervalos) con la media y la mediana marcadas.](figuras/fig5_histograma_elegido.png)

*Figura 5. Histograma elegido (10 intervalos) con la media y la mediana marcadas.*

![Figura 6. Densidad estimada del índice de satisfacción (KDE gaussiano, n = 94).](figuras/fig6_densidad_satisfaccion.png)

*Figura 6. Densidad estimada del índice de satisfacción (KDE gaussiano, n = 94).*

El histograma elegido se concentra en [3.0, 3.4) con 34 personas (36.2 %) y decae hacia ambos lados; la media (2.86) queda 0.14 puntos a la izquierda de la mediana (3.00). Esa separación pequeña indica una distribución casi simétrica con una cola izquierda leve, empujada por los valores de 1.0 y 1.2. El intervalo [4.6, 5.0) queda vacío porque nadie supera 4.4.

La curva de densidad (KDE gaussiano con ancho de Silverman h = 0.32) tiene una moda principal cerca de 3.0, un hombro pequeño hacia 1.2 y se extiende de forma apreciable entre 1.2 y 4.3. El ancho central (Q1–Q3 = 2.40–3.40, es decir 1.00 punto) confirma una dispersión moderada alrededor de 3; la cola izquierda es más pesada que la derecha.

![Figura 7. Índice de satisfacción según origen: respuestas reales y simuladas.](figuras/fig7_comparacion_origen.png)

*Figura 7 (bonus). Índice de satisfacción según origen: respuestas reales y simuladas.*

Al separar por origen, las 34 respuestas reales tienen media 2.76, mediana 3.00 y desviación estándar 1.07, con valores entre 1.00 y 4.40; las 60 simuladas tienen media 2.91, mediana 2.90 y desviación 0.60, con rango de 1.60 a 4.40. La distribución simulada es más angosta y está centrada cerca de 3 por construcción, mientras que la real es más polarizada; por eso el histograma general no debe leerse como evidencia de toda la población.

## 5. Forma, centro, dispersión y percentiles

**Tabla 6. Resumen del índice de satisfacción (escala 1 a 5).**

| Estadístico | Valor |
|---|---:|
| n | 94 |
| Media | 2.86 |
| Mediana (Q2) | 3.00 |
| Moda | 3.00 (18 encuestados) |
| Desviación estándar muestral | 0.80 |
| Mínimo – Máximo | 1.00 – 4.40 |
| Rango | 3.40 |
| Q1 – Q3 (IQR) | 2.40 – 3.40 (1.00) |

**Tabla 7. Percentiles y cuartiles del índice de satisfacción.**

| Percentil | Valor | Interpretación |
|---|---:|---|
| P10 | 1.86 | El 10 % de los encuestados tiene un índice de 1.86 o menos |
| Q1 (P25) | 2.40 | El 25 % de los encuestados tiene un índice de 2.40 o menos |
| Q2 (P50) | 3.00 | La mitad de los encuestados tiene un índice de 3.00 o menos y la otra mitad, 3.00 o más |
| Q3 (P75) | 3.40 | El 75 % de los encuestados tiene un índice de 3.40 o menos |
| P90 | 3.94 | El 90 % de los encuestados tiene un índice de 3.94 o menos; solo el 10 % supera ese valor |

La forma es unimodal (moda 3.00, con 18 casos), aproximadamente simétrica y con una cola izquierda leve. El centro está en 3.00 (mediana) y la media en 2.86: se separan solo 0.14 puntos, lo que es coherente con la leve asimetría negativa. La dispersión es moderada: desviación estándar de 0.80 sobre una escala de 1 a 5, IQR de 1.00 y rango de 3.40. El 50 % central de los encuestados cae entre 2.40 y 3.40, mientras que el 10 % con menor satisfacción se ubica en 1.86 o menos.

## 6. Límites de la evidencia y confidencialidad

- **Composición real vs. simulada:** 34 respuestas son reales (36.2 %) y 60 son simuladas (63.8 %). Las simuladas se generaron con semilla 42 y distribuciones uniformes para los ítems Likert; por eso su índice se concentra cerca de 3 y tiene menor desviación (0.60 frente a 1.07 de las reales). El grupo de mayor de 60 años y las categorías “Otro” y “Ninguno” de P7 aparecen solo en filas simuladas.
- **Selección:** el muestreo real fue por conveniencia con referidos, no probabilístico. La muestra real (n = 34) es pequeña, proviene de la red de contactos del equipo y no tiene margen de error calculable; no representa a todos los clientes de RetailAndina en Quito.
- **Medición y no respuesta:** el índice promedia ítems ordinales Likert como si fueran numéricos, una decisión práctica pero discutible. p7_otro_texto quedó vacía en las 94 filas (nadie especificó “Otro” por escrito) y el archivo ya excluye una respuesta del formulario que marcó “Ninguna” compra en el mes anterior.
- **Confidencialidad (RA3):** el archivo no contiene nombres, correos, teléfonos, cédulas ni direcciones; la edad se registra solo por rangos y cada fila usa un código secuencial anónimo (R001, R002, …). La lista de contactos se mantiene fuera del repositorio y solo se reportan resultados agregados.

Con estos límites, los resultados son **exploratorios**: sirven para orientar una conversación con gerencia, no para estimar con precisión el mercado ni para probar relaciones causales.

## 7. Conclusión para gerencia

Los datos muestran tres señales: el beneficio preferido es **descuentos directos** (33 de 94; 35.1 %), seguido de **2x1** (22; 23.4 %); la intención de inscribirse es débil —**43.6 % nada o poco probable** frente a 34.0 % probable o muy probable—; y la satisfacción general es intermedia, con índice medio **2.86/5**, mediana 3.00 y un 10 % en 1.86 o menos. Para el programa de fidelización conviene priorizar descuentos directos y 2x1, y revisar la propuesta de inscripción porque todavía no genera entusiasmo. Sin embargo, 60 de 94 filas son simuladas y la muestra real (34) es por conveniencia: son hallazgos exploratorios y la decisión final requiere una muestra real y probabilística.

## Referencias

- Bruce, P., Bruce, A., & Gedeck, P. (2020). *Practical Statistics for Data Scientists* (2.ª ed.). O'Reilly Media.
- Matplotlib Development Team. (2026). *Matplotlib documentation*. https://matplotlib.org/stable/
- McKinney, W. (2022). *Python for Data Analysis* (3.ª ed.). O'Reilly Media.
- pandas Development Team. (2026). *pandas documentation*. https://pandas.pydata.org/docs/
- Suárez, C. (2026). *IDSD422 — Estadística y Programación para Ciencia de Datos I: capítulos 2, 3 y 4.3* [Diapositivas del curso]. Escuela Politécnica Nacional.

*Declaración sobre uso de herramientas de inteligencia artificial: se usaron como apoyo en la redacción y el formato del documento; los cálculos, tablas y figuras fueron ejecutados y revisados por el equipo con el script analisis/analisis_grafico.py.*
