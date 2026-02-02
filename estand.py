import pandas as pd

# =========================
# 1. Cargar bases (Excel)
# =========================

s11 = pd.read_excel("Saber11Nacional.xlsx")
spro = pd.read_excel("SaberProNacional.xlsx")
datos = pd.read_excel("2014Post.xlsx")

# =========================
# 2. Normalizar columnas año
# =========================

s11 = s11.rename(columns={
    "año": "anio",
    "Año": "anio"
})

spro = spro.rename(columns={
    "Año": "anio",
    "año": "anio"
})

# =========================
# 3. Seleccionar columnas necesarias
# =========================

# ---- Saber 11 Nacional ----

s11_cols = [
    "anio",
    "punt_global", "Desv_global",
    "punt_lectura_critica", "Desv_lectura_critica",
    "punt_matematicas", "Desv_matematicas",
    "punt_sociales_ciudadanas", "Desv_sociales_ciudadanas",
    "punt_ingles", "Desv_ingles"
]

s11 = s11[s11_cols]

# ---- Saber Pro Nacional ----

spro_cols = [
    "anio",
    "punt_global", "Desv_global",
    "mod_lectura_critica_punt", "Desv_lectura_critica",
    "mod_razona_cuantitat_punt", "Desv_razona_cuantitat",
    "mod_ingles_punt", "Desv_ingles",
    "mod_competen_ciudada_punt", "Desv_competen_ciudada",
    "mod_comuni_escrita_punt", "Desv_comuni_escrita"
]

spro = spro[spro_cols]

# =========================
# 4. Cruces por año
# =========================

# Cruzar Saber 11
datos = datos.merge(
    s11,
    left_on="periodo_Saber11",
    right_on="anio",
    how="left",
    suffixes=("", "_s11")
)

# Cruzar Saber Pro
datos = datos.merge(
    spro,
    left_on="periodo_SaberPro",
    right_on="anio",
    how="left",
    suffixes=("", "_spro")
)

# =========================
# 5. Calcular Z-Score
# =========================

# ---------- SABER 11 ----------

datos["Z11_global"] = (
    (datos["punt_global_y"] - datos["punt_global"]) /
    datos["Desv_global"]
)

datos["Z11_lectura"] = (
    (datos["punt_lenguaje"] - datos["punt_lectura_critica"]) /
    datos["Desv_lectura_critica"]
)

datos["Z11_matematicas"] = (
    (datos["punt_matematicas"] - datos["punt_matematicas_s11"]) /
    datos["Desv_matematicas"]
)

datos["Z11_sociales"] = (
    (datos["punt_ciencias_sociales"] - datos["punt_sociales_ciudadanas"]) /
    datos["Desv_sociales_ciudadanas"]
)

datos["Z11_ingles"] = (
    (datos["punt_ingles"] - datos["punt_ingles_s11"]) /
    datos["Desv_ingles"]
)

# ---------- SABER PRO ----------

datos["ZPro_global"] = (
    (datos["punt_global_y"] - datos["punt_global_spro"]) /
    datos["Desv_global"]
)

datos["ZPro_lectura"] = (
    (datos["mod_lectura_critica_punt"] - datos["mod_lectura_critica_punt_spro"]) /
    datos["Desv_lectura_critica"]
)

datos["ZPro_razonamiento"] = (
    (datos["mod_razona_cuantitat_punt"] - datos["mod_razona_cuantitat_punt_spro"]) /
    datos["Desv_razona_cuantitat"]
)

datos["ZPro_ingles"] = (
    (datos["mod_ingles_punt"] - datos["mod_ingles_punt_spro"]) /
    datos["Desv_ingles"]
)

datos["ZPro_ciudadanas"] = (
    (datos["mod_competen_ciudada_punt"] - datos["mod_competen_ciudada_punt_spro"]) /
    datos["Desv_competen_ciudada"]
)

datos["ZPro_comunicacion"] = (
    (datos["mod_comuni_escrita_punt"] - datos["mod_comuni_escrita_punt_spro"]) /
    datos["Desv_comuni_escrita"]
)

# =========================
# 6. Exportar resultado
# =========================

datos.to_excel("datos_programa_zscore.xlsx", index=False)

print("✅ Archivo generado: datos_programa_zscore.xlsx")
