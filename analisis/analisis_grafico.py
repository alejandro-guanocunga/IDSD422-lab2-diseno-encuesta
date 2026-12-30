# analisis_grafico.py — Avance del Hito 2 (Equipo 7, RetailAndina)
# Ejecutar desde la raíz del repositorio:
#   python analisis/analisis_grafico.py
#
# Lee plantillas/encuesta_respuestas.csv, imprime las tablas del informe
# y guarda las figuras en analisis/figuras/.
# No se escriben resultados a mano: todo se calcula desde el CSV.

import sys
from pathlib import Path

# En Windows la consola suele usar cp1252 y no muestra bien ≈, – o las tildes
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import matplotlib
matplotlib.use("Agg")  # permite guardar figuras sin abrir una ventana

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# --- Rutas y constantes -----------------------------------------------------
RAIZ = Path(__file__).resolve().parent.parent
CSV = RAIZ / "plantillas" / "encuesta_respuestas.csv"
SALIDA = RAIZ / "analisis" / "figuras"
SALIDA.mkdir(parents=True, exist_ok=True)

SEMILLA = 42          # semilla fija para que el jitter sea reproducible
LIMITES_INDICE = (1.0, 5.0)  # la escala Likert va de 1 a 5
N_BINS = [10, 20, 40]

# Colores sobrios y consistentes en todas las figuras
AZUL = "#205080"
ORO = "#8a6d1f"
ROJO = "#b23a2b"
GRIS = "#6b7280"

# Columnas del cuestionario
P5 = ["p5_atencion", "p5_precios", "p5_variedad", "p5_limpieza", "p5_comodidad"]
P8 = ["p8_descuentos", "p8_puntos", "p8_2x1", "p8_cupones",
      "p8_entrega_domicilio", "p8_ofertas_personalizadas"]
P6 = ["p6_abarrotes", "p6_lacteos", "p6_carnicos", "p6_frutas_vegetales",
      "p6_bebidas", "p6_limpieza_aseo", "p6_cuidado_personal", "p6_otro"]

# Etiquetas legibles para las categorías codificadas
ETIQUETAS_P1 = {1: "18–20", 2: "21–30", 3: "31–40",
                4: "41–50", 5: "51–60", 6: "Mayor a 60 años"}
ETIQUETAS_P2 = {1: "Nada\nprobable", 2: "Poco\nprobable", 3: "Neutral",
                4: "Probable", 5: "Muy\nprobable"}
ETIQUETAS_P7 = {
    "descuentos_directos": "Descuentos directos",
    "puntos": "Acumulación de puntos",
    "2x1": "Productos 2x1",
    "cupones": "Cupones de regalo",
    "otro": "Otro",
    "ninguno": "Ninguno",
}


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


def tabla_frecuencia(datos, orden=None, etiquetas=None):
    """Devuelve frecuencia absoluta, relativa, porcentaje y acumuladas."""
    conteo = datos.value_counts()
    if orden is not None:
        conteo = conteo.reindex(orden, fill_value=0)
    else:
        conteo = conteo.sort_values(ascending=False)

    tabla = pd.DataFrame({"f": conteo.astype(int)})
    tabla["rel"] = tabla["f"] / tabla["f"].sum()
    tabla["pct"] = (tabla["rel"] * 100).round(1)
    tabla["F"] = tabla["f"].cumsum()
    tabla["F_pct"] = (tabla["F"] / tabla["f"].sum() * 100).round(1)

    # Las frecuencias deben cerrar siempre en n y en 1.0
    assert tabla["f"].sum() == len(datos)
    assert abs(tabla["rel"].sum() - 1.0) < 1e-9

    if etiquetas is not None:
        tabla.index = [etiquetas.get(i, str(i)) for i in tabla.index]
    return tabla


def mostrar(nombre, tabla):
    """Imprime una tabla con formato legible en consola."""
    print(f"\n--- {nombre} ---")
    print(tabla.round(3).to_string())


def verificar_datos(df):
    """Revisa dimensiones, tipos, faltantes y composición real/simulada."""
    print("=" * 68)
    print("1. VERIFICACIÓN DE LOS DATOS")
    print("=" * 68)
    print(f"Filas: {df.shape[0]} | Columnas: {df.shape[1]}")
    print("\nDtypes:")
    print(df.dtypes.to_string())

    print("\nFaltantes por columna (solo columnas con NaN):")
    faltantes = df.isna().sum()
    print(faltantes[faltantes > 0].to_string())

    print("\nRespuestas por origen:")
    origen = df["origen"].value_counts()
    for etiqueta, n in origen.items():
        print(f"  {etiqueta}: {n} ({n / len(df) * 100:.1f} %)")

    # Comprobaciones básicas
    assert set(df["origen"].dropna().unique()) <= {"real", "simulada"}
    assert df["p1_edad"].between(1, 6).all()
    assert df["p2_prob_inscripcion"].between(1, 5).all()
    assert df["p3_frecuencia"].between(1, 4).all()  # el 0 ya fue excluido
    assert df["p4_gasto"].between(1, 5).all()
    assert df[P5].apply(lambda c: c.between(1, 5)).all().all()
    assert df[P8].apply(lambda c: c.between(1, 5)).all().all()
    assert df[P6].apply(lambda c: c.isin([0, 1])).all().all()

    print("\nCategorías observadas en variables clave:")
    print("  p1_edad (rangos):", sorted(df["p1_edad"].unique().tolist()))
    print("  p2_prob_inscripcion:", sorted(df["p2_prob_inscripcion"].unique().tolist()))
    print("  p7_beneficio:", sorted(df["p7_beneficio"].dropna().unique().tolist()))


def agregar_indice(df):
    """Crea el índice de satisfacción: promedio de los 5 aspectos de P5."""
    df = df.copy()
    df["indice_satisfaccion"] = df[P5].mean(axis=1)
    assert df["indice_satisfaccion"].between(1, 5).all()
    return df


def imprimir_tablas_categoricas(df):
    """Tablas de frecuencia de las variables categóricas y ordinales clave."""
    mostrar("Origen (nominal binaria)",
            tabla_frecuencia(df["origen"]))

    p7 = df["p7_beneficio"].map(ETIQUETAS_P7)
    mostrar("P7. Beneficio que valoraría más (nominal, ordenado por magnitud)",
            tabla_frecuencia(p7))

    mostrar("P2. Probabilidad de inscribirse (ordinal)",
            tabla_frecuencia(df["p2_prob_inscripcion"],
                             orden=[1, 2, 3, 4, 5],
                             etiquetas=ETIQUETAS_P2))

    mostrar("P1. Rango de edad (ordinal)",
            tabla_frecuencia(df["p1_edad"], orden=[1, 2, 3, 4, 5, 6],
                             etiquetas=ETIQUETAS_P1))

    # Resumen de todos los ítems P5 y P8 (promedios por ítem)
    print("\n--- Promedio de los ítems P5 (satisfacción, escala 1–5) ---")
    print(df[P5].mean().round(2).sort_values(ascending=False).to_string())
    print("\n--- Promedio de los ítems P8 (importancia, escala 1–5) ---")
    print(df[P8].mean().round(2).sort_values(ascending=False).to_string())

    # P6: porcentaje de personas que marcaron cada opción (selección múltiple)
    print("\n--- P6. Porcentaje que marcó cada tipo de producto ---")
    print((df[P6].mean() * 100).round(1).sort_values(ascending=False).to_string())


def tabla_intervalos(datos, bins=10, limites=LIMITES_INDICE):
    """Tabla de intervalos [a, b) con amplitud constante, marca y frecuencias."""
    conteos, bordes = np.histogram(datos, bins=bins, range=limites)
    amplitud = (limites[1] - limites[0]) / bins

    intervalos = [f"[{bordes[i]:.1f}, {bordes[i + 1]:.1f})"
                  for i in range(bins)]
    tabla = pd.DataFrame({
        "intervalo": intervalos,
        "marca": (bordes[:-1] + bordes[1:]) / 2,
        "f": conteos.astype(int),
    })
    tabla["rel"] = tabla["f"] / tabla["f"].sum()
    tabla["pct"] = (tabla["rel"] * 100).round(1)
    tabla["F"] = tabla["f"].cumsum()
    tabla["amplitud"] = amplitud

    assert tabla["f"].sum() == len(datos)
    assert np.isclose(tabla["rel"].sum(), 1.0)
    return tabla


def imprimir_tablas_numericas(df):
    """Tabla de intervalos del índice y comparación de 10, 20 y 40 bins."""
    s = df["indice_satisfaccion"]

    print("\n" + "=" * 68)
    print("2. VARIABLE NUMÉRICA PRINCIPAL: ÍNDICE DE SATISFACCIÓN")
    print("=" * 68)
    print(f"n = {len(s)} | media = {s.mean():.3f} | mediana = {s.median():.3f} "
          f"| desv. est. = {s.std(ddof=1):.3f}")

    tabla = tabla_intervalos(s, bins=10)
    print("\n--- Tabla de intervalos de clase (10 intervalos, amplitud 0.4) ---")
    print(tabla.round(3).to_string(index=False))

    # Comparación de alternativas de bins con los mismos límites
    print("\n--- Comparación de bins (mismos límites 1.0–5.0) ---")
    filas = []
    for k in N_BINS:
        conteos, _ = np.histogram(s, bins=k, range=LIMITES_INDICE)
        filas.append({
            "bins": k,
            "amplitud": round((LIMITES_INDICE[1] - LIMITES_INDICE[0]) / k, 3),
            "bins_vacios": int((conteos == 0).sum()),
            "max_f": int(conteos.max()),
            "promedio_por_bin": round(conteos.mean(), 2),
        })
        print(f"  {k} bins: {conteos.tolist()}")
    comparacion = pd.DataFrame(filas)
    print(comparacion.to_string(index=False))

    # Fórmulas de apoyo vistas en clase
    iqr = s.quantile(0.75) - s.quantile(0.25)
    h_fd = 2 * iqr / len(s) ** (1 / 3)
    k_sturges = 1 + np.log2(len(s))
    print("\nApoyo con fórmulas (no deciden por sí solas):")
    print(f"  Sturges: k ≈ {k_sturges:.1f} intervalos")
    print(f"  Freedman–Diaconis: amplitud ≈ {h_fd:.2f} "
          f"→ {np.ceil((s.max() - s.min()) / h_fd):.0f} intervalos en el rango observado")

    # Percentiles y cuartiles
    print("\n--- Percentiles y cuartiles ---")
    p = s.quantile([0.10, 0.25, 0.50, 0.75, 0.90])
    for nombre, valor in zip(["P10", "Q1", "Q2 (mediana)", "Q3", "P90"], p):
        print(f"  {nombre}: {valor:.2f}")

    # Estadísticos por origen (para el bonus de comparación por grupo)
    print("\n--- Índice de satisfacción por origen ---")
    resumen = (df.groupby("origen")["indice_satisfaccion"]
               .agg(n="count", media="mean", mediana="median",
                    desv="std", minimo="min", maximo="max")
               .round(2))
    print(resumen.to_string())


def fig1_barras_nominal(df):
    """Figura 1: barras horizontales ordenadas de P7 (nominal)."""
    p7 = df["p7_beneficio"].map(ETIQUETAS_P7)
    conteo = p7.value_counts().sort_values(ascending=True)

    fig, ax = plt.subplots(figsize=(6.2, 3.4))
    barras = ax.barh(conteo.index, conteo.values, color=AZUL, edgecolor="white")
    ax.set_title(f"Beneficio que los encuestados valorarían más (n = {len(df)})",
                 fontsize=11)
    ax.set_xlabel("Encuestados (personas)")
    ax.set_ylabel("")
    ax.set_xlim(0, conteo.max() * 1.28)
    ax.xaxis.grid(True, alpha=0.25)
    ax.set_axisbelow(True)

    for barra, valor in zip(barras, conteo.values):
        porcentaje = valor / len(df) * 100
        ax.text(valor + conteo.max() * 0.02, barra.get_y() + barra.get_height() / 2,
                f"{valor} ({porcentaje:.1f} %)",
                va="center", fontsize=9)

    guardar(fig, "fig1_barras_beneficio")


def fig2_barras_ordinal(df):
    """Figura 2: barras verticales de P2 respetando el orden de la escala."""
    tabla = tabla_frecuencia(df["p2_prob_inscripcion"],
                             orden=[1, 2, 3, 4, 5],
                             etiquetas=ETIQUETAS_P2)

    fig, ax = plt.subplots(figsize=(6.2, 3.4))
    barras = ax.bar(tabla.index, tabla["f"], color=AZUL, edgecolor="white")
    ax.set_title(f"Disposición a inscribirse en el programa de fidelización (n = {len(df)})",
                 fontsize=10.5)
    ax.set_ylabel("Encuestados (personas)")
    ax.set_xlabel("Escala de probabilidad")
    ax.set_ylim(0, tabla["f"].max() * 1.24)
    ax.yaxis.grid(True, alpha=0.25)
    ax.set_axisbelow(True)

    for barra, valor in zip(barras, tabla["f"]):
        ax.text(barra.get_x() + barra.get_width() / 2, valor + tabla["f"].max() * 0.02,
                f"{valor}\n({valor / len(df) * 100:.1f} %)",
                ha="center", va="bottom", fontsize=8.5)

    guardar(fig, "fig2_barras_ordinal_inscripcion")


def fig3_puntos(df):
    """Figura 3: un punto por encuestado con jitter reproducible."""
    s = df["indice_satisfaccion"].to_numpy()
    rng = np.random.default_rng(SEMILLA)
    jitter = rng.uniform(-0.28, 0.28, len(s))
    x = np.arange(len(s))
    mediana = np.median(s)

    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    ax.scatter(x + jitter, s, color=AZUL, alpha=0.55, s=24, edgecolor="none",
               label="Un encuestado")
    ax.axhline(mediana, color=ORO, linestyle="--", linewidth=1.5,
               label=f"Mediana = {mediana:.2f}")
    ax.set_title(f"Índice de satisfacción de cada encuestado (n = {len(s)})",
                 fontsize=11)
    ax.set_ylabel("Índice de satisfacción (1 a 5)")
    ax.set_xlabel("Encuestados (jitter reproducible; un punto por persona)")
    ax.set_ylim(0, 5)
    ax.set_yticks(range(0, 6))
    ax.set_xticks([])
    ax.yaxis.grid(True, alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", fontsize=8, frameon=False)

    guardar(fig, "fig3_puntos_satisfaccion")


def fig4_histogramas_comparados(df):
    """Figura 4: histogramas con 10, 20 y 40 bins y los mismos límites."""
    s = df["indice_satisfaccion"]
    fig, ejes = plt.subplots(1, 3, figsize=(9.4, 3.1), sharey=True)

    # El mismo máximo del eje Y para poder comparar los tres paneles
    max_f = max(np.histogram(s, bins=k, range=LIMITES_INDICE)[0].max()
                for k in N_BINS)
    titulos = {10: "10 intervalos (elegido)", 20: "20 intervalos",
               40: "40 intervalos"}

    for ax, k in zip(ejes, N_BINS):
        conteos, _ = np.histogram(s, bins=k, range=LIMITES_INDICE)
        ax.hist(s, bins=k, range=LIMITES_INDICE, color=AZUL,
                edgecolor="white", linewidth=0.6)
        ax.set_title(titulos[k], fontsize=10)
        ax.set_xlim(*LIMITES_INDICE)
        ax.set_ylim(0, max_f * 1.22)
        ax.set_xlabel("Índice de satisfacción")
        ax.grid(axis="y", alpha=0.2)
        ax.set_axisbelow(True)
        vacios = int((conteos == 0).sum())
        ax.text(0.98, 0.95, f"bins vacíos: {vacios}\nmáx.: {conteos.max()}",
                transform=ax.transAxes, ha="right", va="top", fontsize=8,
                bbox=dict(boxstyle="round,pad=0.25", facecolor="white",
                          edgecolor="#cccccc", alpha=0.9))
        # Etiquetar los conteos solo donde la barra es suficientemente ancha
        if k == 10:
            bordes = np.linspace(LIMITES_INDICE[0], LIMITES_INDICE[1], k + 1)
            for i, valor in enumerate(conteos):
                ax.text((bordes[i] + bordes[i + 1]) / 2, valor + 0.3,
                        str(valor), ha="center", va="bottom", fontsize=8)

    ejes[0].set_ylabel("Encuestados (frecuencia)")
    fig.tight_layout()
    guardar(fig, "fig4_histogramas_comparados")


def fig5_histograma_elegido(df):
    """Figura 5: histograma de 10 bins con media y mediana marcadas."""
    s = df["indice_satisfaccion"]
    media, mediana = s.mean(), s.median()
    conteos, bordes = np.histogram(s, bins=10, range=LIMITES_INDICE)

    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    ax.hist(s, bins=10, range=LIMITES_INDICE, color=AZUL,
            edgecolor="white", linewidth=0.8)
    ax.axvline(media, color=ROJO, linestyle="--", linewidth=1.6,
               label=f"Media = {media:.2f}")
    ax.axvline(mediana, color=ORO, linestyle="--", linewidth=1.6,
               label=f"Mediana = {mediana:.2f}")
    ax.set_title(f"Histograma del índice de satisfacción (10 intervalos, n = {len(s)})",
                 fontsize=11)
    ax.set_xlabel("Índice de satisfacción (1 a 5)")
    ax.set_ylabel("Encuestados (frecuencia)")
    ax.set_xlim(*LIMITES_INDICE)
    ax.set_ylim(0, conteos.max() * 1.24)
    ax.yaxis.grid(True, alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", fontsize=8.5, frameon=False)

    for i, valor in enumerate(conteos):
        ax.text((bordes[i] + bordes[i + 1]) / 2, valor + 0.35,
                str(valor), ha="center", va="bottom", fontsize=8.5)

    guardar(fig, "fig5_histograma_elegido")


def fig6_densidad(df):
    """Figura 6: curva de densidad gaussiana (KDE) con ancho de Silverman."""
    s = df["indice_satisfaccion"].to_numpy()
    n = len(s)
    desv = s.std(ddof=1)
    iqr = np.quantile(s, 0.75) - np.quantile(s, 0.25)
    # Regla de Silverman: ancho de banda para suavizar la curva
    h = 1.06 * min(desv, iqr / 1.34) * n ** (-1 / 5)

    x = np.linspace(0.8, 4.8, 400)
    # Densidad gaussiana: promedio de una campana centrada en cada dato
    dens = np.mean(
        np.exp(-0.5 * ((x[:, None] - s[None, :]) / h) ** 2) / (h * np.sqrt(2 * np.pi)),
        axis=1,
    )

    fig, ax = plt.subplots(figsize=(6.2, 3.4))
    ax.fill_between(x, dens, color=AZUL, alpha=0.18)
    ax.plot(x, dens, color=AZUL, linewidth=2)
    ax.axvline(np.median(s), color=ORO, linestyle="--", linewidth=1.4,
               label=f"Mediana = {np.median(s):.2f}")
    ax.set_title(f"Densidad estimada del índice de satisfacción (n = {n})",
                 fontsize=11)
    ax.set_xlabel("Índice de satisfacción (1 a 5)")
    ax.set_ylabel("Densidad (probabilidad por unidad)")
    ax.set_xlim(0.8, 4.8)
    ax.set_ylim(bottom=0)
    ax.yaxis.grid(True, alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", fontsize=8.5, frameon=False)

    print(f"\nKDE: ancho de banda de Silverman h = {h:.3f}")
    guardar(fig, "fig6_densidad_satisfaccion")


def fig7_comparacion_origen(df):
    """Bonus: índice de satisfacción comparado por origen (real / simulada)."""
    grupos = ["real", "simulada"]
    colores = {"real": AZUL, "simulada": GRIS}
    rng = np.random.default_rng(SEMILLA)

    fig, ax = plt.subplots(figsize=(6.2, 3.4))
    for posicion, grupo in enumerate(grupos):
        valores = df.loc[df["origen"] == grupo, "indice_satisfaccion"].to_numpy()
        jitter = rng.uniform(-0.18, 0.18, len(valores))
        ax.scatter(posicion + jitter, valores, color=colores[grupo],
                   alpha=0.60, s=24, edgecolor="none")
        mediana = np.median(valores)
        ax.hlines(mediana, posicion - 0.28, posicion + 0.28,
                  color=ROJO, linewidth=1.8)
        ax.text(posicion, 5.12,
                f"n = {len(valores)}\nmediana = {mediana:.2f} · media = {valores.mean():.2f}",
                ha="center", va="bottom", fontsize=8.5)

    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Reales", "Simuladas"])
    ax.set_xlim(-0.6, 1.6)
    ax.set_ylim(0, 5.9)
    ax.set_yticks(range(0, 6))
    ax.set_ylabel("Índice de satisfacción (1 a 5)")
    ax.set_xlabel("Origen de la respuesta")
    ax.set_title(f"Índice de satisfacción según origen (n = {len(df)})",
                 fontsize=11)
    ax.yaxis.grid(True, alpha=0.25)
    ax.set_axisbelow(True)

    guardar(fig, "fig7_comparacion_origen")


def main():
    df = pd.read_csv(CSV)
    verificar_datos(df)
    df = agregar_indice(df)

    imprimir_tablas_categoricas(df)
    imprimir_tablas_numericas(df)

    # Figuras del informe (6 mínimas + 1 de comparación por grupo)
    fig1_barras_nominal(df)
    fig2_barras_ordinal(df)
    fig3_puntos(df)
    fig4_histogramas_comparados(df)
    fig5_histograma_elegido(df)
    fig6_densidad(df)
    fig7_comparacion_origen(df)

    figuras = sorted(SALIDA.glob("fig*.png"))
    assert len(figuras) == 7, "Faltan figuras por generar"
    print(f"\nListo: {len(figuras)} figuras guardadas en {SALIDA}")
    for ruta in figuras:
        print("  -", ruta.name)


if __name__ == "__main__":
    main()
