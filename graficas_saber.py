import pandas as pd
import matplotlib.pyplot as plt
import os

# =========================
# 1. Ruta del archivo
# =========================
ruta_base = r"D:\proyecto\Saber11-SaberproINgsis.csv"
ruta_salida = r"D:\proyecto\graficas"

# Crear carpeta de salida si no existe
os.makedirs(ruta_salida, exist_ok=True)

# =========================
# 2. Cargar datos
# =========================
df = pd.read_csv(
    ruta_base,
    encoding="latin1",
    sep=";",
    engine="python",
)

print("Registros:", df.shape)
print(df.head())

# =========================
# 3. Limpieza básica
# =========================
cols_puntajes = [
    "punt_global_x",
    "punt_global_y",
    "punt_matematicas",
    "punt_lectura_critica",
    "punt_comp_ciudadanas",
    "punt_ingles"
]

for col in cols_puntajes:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# =========================
# 4. GRÁFICAS SOCIODEMOGRÁFICAS
# =========================

# --- Género ---
plt.figure()
df["estu_genero_x"].value_counts().plot(kind="bar")
plt.title("Distribución por Género")
plt.xlabel("Género")
plt.ylabel("Cantidad")
plt.tight_layout()
plt.savefig(os.path.join(ruta_salida, "01_genero.png"), dpi=300)
plt.show()

# --- Estrato ---
plt.figure()
df["fami_estratovivienda_x"].value_counts().sort_index().plot(kind="bar")
plt.title("Distribución por Estrato")
plt.xlabel("Estrato")
plt.ylabel("Cantidad")
plt.tight_layout()
plt.savefig(os.path.join(ruta_salida, "02_estrato.png"), dpi=300)
plt.show()

# --- Área de residencia ---
plt.figure()
df["estu_areareside_x"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Área de Residencia")
plt.ylabel("")
plt.tight_layout()
plt.savefig(os.path.join(ruta_salida, "03_area_residencia.png"), dpi=300)
plt.show()

# =========================
# 5. GRÁFICAS DE PUNTAJES
# =========================

# --- Histograma Saber 11 ---
plt.figure()
df["punt_global_x"].dropna().plot(kind="hist", bins=30)
plt.title("Distribución Puntaje Global Saber 11")
plt.xlabel("Puntaje")
plt.ylabel("Frecuencia")
plt.tight_layout()
plt.savefig(os.path.join(ruta_salida, "04_hist_saber11.png"), dpi=300)
plt.show()

# --- Histograma Saber Pro ---
plt.figure()
df["punt_global_y"].dropna().plot(kind="hist", bins=30)
plt.title("Distribución Puntaje Global Saber Pro")
plt.xlabel("Puntaje")
plt.ylabel("Frecuencia")
plt.tight_layout()
plt.savefig(os.path.join(ruta_salida, "05_hist_saberpro.png"), dpi=300)
plt.show()

# --- Boxplot por género ---
plt.figure()
df.boxplot(column="punt_global_x", by="estu_genero_x")
plt.title("Saber 11 por Género")
plt.suptitle("")
plt.xlabel("Género")
plt.ylabel("Puntaje")
plt.tight_layout()
plt.savefig(os.path.join(ruta_salida, "06_boxplot_genero.png"), dpi=300)
plt.show()

# =========================
# 6. RELACIÓN SABER 11 vs SABER PRO
# =========================

df_rel = df[["punt_global_x", "punt_global_y"]].dropna()

plt.figure()
plt.scatter(df_rel["punt_global_x"], df_rel["punt_global_y"], alpha=0.4)
plt.title("Relación Puntaje Saber 11 vs Saber Pro")
plt.xlabel("Saber 11")
plt.ylabel("Saber Pro")
plt.tight_layout()
plt.savefig(os.path.join(ruta_salida, "07_relacion_saber11_saberpro.png"), dpi=300)
plt.show()

# =========================
# 7. PROMEDIOS POR ESTRATO
# =========================

plt.figure()
prom_estrato = df.groupby("fami_estratovivienda_x")["punt_global_x"].mean()
prom_estrato.plot(kind="bar")
plt.title("Promedio Puntaje Saber 11 por Estrato")
plt.xlabel("Estrato")
plt.ylabel("Puntaje Promedio")
plt.tight_layout()
plt.savefig(os.path.join(ruta_salida, "08_promedio_estrato.png"), dpi=300)
plt.show()

# ======================================================
# 8. NUEVO → PROMEDIOS POR COMPETENCIA Y POR PERÍODO
# ======================================================

competencias = [
    "punt_matematicas",
    "punt_lectura_critica",
    "punt_comp_ciudadanas",
    "punt_ingles"
]

# ---------- SABER 11 ----------
if "periodo_x" in df.columns:
    for comp in competencias:
        if comp in df.columns:
            tabla = df.groupby("periodo_x")[comp].mean()

            plt.figure()
            tabla.plot(kind="bar")
            plt.title(f"Saber 11 - Promedio {comp} por Período")
            plt.xlabel("Período")
            plt.ylabel("Puntaje Promedio")
            plt.tight_layout()

            nombre = f"09_saber11_{comp}_periodo.png"
            plt.savefig(os.path.join(ruta_salida, nombre), dpi=300)
            plt.show()

# ---------- SABER PRO ----------
if "periodo_y" in df.columns:
    for comp in competencias:
        if comp in df.columns:
            tabla = df.groupby("periodo_y")[comp].mean()

            plt.figure()
            tabla.plot(kind="bar")
            plt.title(f"Saber Pro - Promedio {comp} por Período")
            plt.xlabel("Período")
            plt.ylabel("Puntaje Promedio")
            plt.tight_layout()

            nombre = f"10_saberpro_{comp}_periodo.png"
            plt.savefig(os.path.join(ruta_salida, nombre), dpi=300)
            plt.show()

print("✅ Todas las gráficas fueron generadas en:", ruta_salida)
