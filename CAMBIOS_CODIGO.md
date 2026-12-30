# Cambios en el código — Avance del Hito 2

**Equipo 7:** Jeriel López, Alejandro Guanocunga
**Fecha:** 30/12/2026
**Repositorio:** github.com/alejandro-guanocunga/IDSD422-lab2-diseno-encuesta

Este archivo resume qué archivos agregué para el avance del Hito 2 y por qué no modifiqué los scripts que ya estaban en el repositorio.

## 1. Archivos nuevos

- `analisis/analisis_grafico.py`: script principal en Python. Lee `plantillas/encuesta_respuestas.csv`, verifica los datos, calcula las tablas de frecuencia y los estadísticos del índice de satisfacción, y genera las siete figuras.
- `analisis/figuras/fig1_barras_beneficio.png` a `fig7_comparacion_origen.png`: figuras que produce el script (PNG a 150 dpi). Las seis primeras son las mínimas del trabajo y la séptima es la comparación por grupo para el bonus.
- `analisis/informe.md`: informe del Hito 2 con las tablas, las figuras y la interpretación.
- `analisis/informe.pdf`: el mismo informe exportado a PDF (4 páginas, formato A4).
- `CAMBIOS_CODIGO.md`: este resumen.

## 2. Archivos que no toqué

No modifiqué los scripts anteriores porque ya funcionan y porque el análisis del Hito 2 debe leer el CSV tal como quedó en el Hito 1:

- `scripts/generar_simulados.py`: genera las 60 filas simuladas con semilla 42. No lo volví a correr para no reemplazar los archivos actuales de `plantillas/`.
- `scripts/Leer_forms.py`: convierte la exportación de Google Forms al CSV codificado y excluye la respuesta con P3 = 0. El archivo `plantillas/encuesta_respuestas.csv` ya es el resultado de ese proceso.
- `scripts/verificacion_encuesta.py` y `scripts/verificacion_encuesta.R`: son la auditoría del Laboratorio 2 (dtypes, faltantes y distribución por origen). No los cambié; la verificación del Hito 2 está incluida dentro de `analisis/analisis_grafico.py`.
- `plantillas/encuesta_respuestas.csv`, `plantillas/encuesta_reales.csv`, `plantillas/encuesta_simulados.csv`, `plantillas/respuestas_forms.csv`: son los datos; quedaron iguales.
- `Informe/plantilla-encuesta.md` y `Informe/encuesta_satisfaccion.pdf`: son la entrega del Hito 1; no los modifiqué.

## 3. Qué hace `analisis/analisis_grafico.py`

El script está organizado en funciones cortas para que se pueda leer y modificar:

1. **Rutas y constantes.** `RAIZ` se obtiene con `Path(__file__).resolve().parent.parent`, así el script encuentra el CSV y crea `analisis/figuras/` aunque se ejecute desde otra carpeta. La semilla del jitter es `SEMILLA = 42` y los colores son fijos para todas las figuras.
2. **`verificar_datos(df)`.** Imprime filas, columnas, dtypes, faltantes y cuántas respuestas hay por `origen`. También comprueba con `assert` que las categorías estén en los rangos del cuestionario (p1 de 1 a 6, p2/p4/p5/p8 de 1 a 5, p3 de 1 a 4 y p6 en 0/1).
3. **`agregar_indice(df)`.** Crea la variable `indice_satisfaccion` como el promedio de los cinco ítems de P5 (`p5_atencion`, `p5_precios`, `p5_variedad`, `p5_limpieza`, `p5_comodidad`). No se escribe ningún promedio a mano: se calcula con `df[P5].mean(axis=1)`.
4. **`tabla_frecuencia()`.** Calcula frecuencia absoluta (`f`), relativa (`rel`), porcentaje, frecuencia acumulada (`F`) y porcentaje acumulado. Al final hace `assert` para comprobar que `f` suma el total de datos y que `rel` suma 1.0. Se usa para `origen`, `p7_beneficio`, `p2_prob_inscripcion` y `p1_edad`.
5. **`tabla_intervalos()`.** Usa `np.histogram()` con `range=(1.0, 5.0)` y 10 bins para armar la tabla de intervalos `[a, b)` con marca de clase, amplitud 0.4, frecuencias relativas y acumuladas. También comprueba que los conteos sumen 94 y las relativas 1.0.
6. **Funciones de figuras (`fig1_...` a `fig7_...`).** Cada una construye su gráfico con pandas/matplotlib y lo guarda con `guardar()`, que aplica `bbox_inches="tight"`, fondo blanco y 150 dpi. Las figuras 1 y 2 son barras (nominal y ordinal), la 3 es de puntos con jitter reproducible, la 4 compara 10/20/40 bins con los mismos límites, la 5 marca media y mediana, la 6 es la densidad y la 7 compara reales contra simuladas.
7. **Densidad sin librerías extra.** La curva de densidad se calcula en `fig6_densidad()` con una KDE gaussiana hecha con NumPy y el ancho de banda de Silverman (`h = 1.06 * min(desv, IQR / 1.34) * n ** (-1/5)`). No hizo falta instalar `scipy`.
8. **Salida en consola.** Al ejecutar el script se imprimen todas las tablas, los conteos de los tres histogramas, los percentiles (P10, Q1, Q2, Q3, P90), el resumen por origen y el ancho de banda de la KDE. Al final verifica que existan las siete figuras.

## 4. Decisiones que tomé (para que se entienda el porqué)

- **No hay resultados escritos a mano.** Los 94 registros, los conteos, los promedios, los percentiles y los gráficos salen del CSV cada vez que se corre el script. En el informe se copiaron las cifras que imprimió el script, pero el código no las tiene fijas.
- **Se trabajó con las 94 filas del archivo integrado.** El Hito 2 pide analizar el CSV de la encuesta con reales y simuladas declaradas. Para no ocultar el efecto de las simuladas, se agregó la Figura 7 y el resumen por `origen`; además, el informe aclara que las 60 filas simuladas concentran el índice cerca de 3 y reducen la dispersión.
- **El índice de satisfacción es una variable derivada.** El cuestionario no traía una variable numérica continua, así que se construyó el promedio de los cinco ítems de P5. Es la variable numérica principal para el histograma, la densidad y los percentiles; en el informe se advierte que promediar ítems Likert es una decisión práctica pero discutible.
- **Se respetó la regla “primero clasifico, después elijo el gráfico”.** Las escalas ordinales van en barras ordenadas y no en pastel; el pastel no se usó porque P2 tiene cinco categorías y P7 quedó con seis. Las barras de P7 están ordenadas por magnitud y son horizontales porque las etiquetas son largas.
- **Se usó el mismo estilo en todas las figuras.** Colores azul, oro, rojo y gris definidos al inicio; títulos que indican qué se muestra; ejes con unidades; escala desde cero en barras, puntos e histogramas; sin 3D ni sombras.
- **No se agregó versión en R.** La rúbrica del Hito 2 no pide los dos lenguajes (el bonus es por la comparación por grupo, que sí se incluyó). Además, en el equipo no teníamos R instalado para probar un script `.R`; preferí no dejar código sin ejecutar.

## 5. Cómo se ejecuta

Desde la raíz del repositorio:

```bash
python analisis/analisis_grafico.py
```

Requiere Python 3.9 o superior con `pandas`, `numpy` y `matplotlib` (las mismas librerías del curso). Al terminar, las figuras quedan en `analisis/figuras/` y las tablas se muestran en la consola. El PDF `analisis/informe.pdf` se exportó desde `analisis/informe.md` en formato A4 con 4 páginas.

## 6. Verificación rápida de que todo corre

Lo ejecuté desde la raíz del repositorio con el CSV actual y el script terminó sin errores, con este resumen:

- 94 filas × 27 columnas (34 reales y 60 simuladas).
- Sin faltantes en las preguntas; solo `p7_otro_texto` con 94 nulos.
- Tablas de frecuencia cerrando en 94 y en 1.0000.
- 7 figuras guardadas en `analisis/figuras/`.
- `analisis/informe.pdf` con 4 páginas (límite máximo del trabajo).
