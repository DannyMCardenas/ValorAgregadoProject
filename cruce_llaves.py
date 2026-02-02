import pandas as pd
import os

# =========================
# 1. RUTAS
# =========================
RUTA_BASE = r"D:\proyecto\base_cruce.xlsx"
CARPETAS_TXT = {
    
    "despues2014": r"D:\proyecto\despues2014"
}
SALIDA = r"D:\proyecto\resultado_cruce.xlsx"

# =========================
# 2. CARGAR BASE PRINCIPAL
# =========================
print("📥 Cargando base principal...")

df_base = pd.read_excel(RUTA_BASE)

# Normalizar nombre de columna
df_base.columns = df_base.columns.str.strip().str.lower()

# Si viene con _x lo corregimos
if "estu_consecutivo_x" in df_base.columns:
    df_base.rename(columns={"estu_consecutivo_x": "estu_consecutivo"}, inplace=True)

print("Columnas base:", df_base.columns.tolist())

# Validación mínima
if "estu_consecutivo" not in df_base.columns:
    raise Exception("❌ La base principal no tiene la columna 'estu_consecutivo'")

# Limpieza de llave base
df_base["estu_consecutivo"] = (
    df_base["estu_consecutivo"]
        .astype(str)
        .str.strip()
        .str.replace(".0", "", regex=False)
)

print("✔ Base cargada correctamente")
print("Registros base:", len(df_base))

# =========================
# 3. PROCESAR TXT
# =========================
df_resultados = []

for nombre_carpeta, ruta_carpeta in CARPETAS_TXT.items():
    print(f"\n📂 Procesando carpeta: {nombre_carpeta}")

    archivos = [f for f in os.listdir(ruta_carpeta) if f.endswith(".txt")]
    print("   ➜ Archivos encontrados:", len(archivos))

    for archivo in archivos:
        ruta_archivo = os.path.join(ruta_carpeta, archivo)
        print(f"      Leyendo: {archivo}")

        try:
            df_txt = pd.read_csv(
                ruta_archivo,
                sep=";",
                encoding="latin1",
                low_memory=False
            )

            # Normalizar columnas
            df_txt.columns = df_txt.columns.str.strip().str.lower()

            print("      Columnas TXT:", df_txt.columns.tolist()[:5], "...")

            if "estu_consecutivo" not in df_txt.columns:
                print("      ⚠️ No existe estu_consecutivo en este archivo")
                continue

            # Limpieza de llave TXT
            df_txt["estu_consecutivo"] = (
                df_txt["estu_consecutivo"]
                    .astype(str)
                    .str.strip()
                    .str.replace(".0", "", regex=False)
            )

            # =========================
            # 4. MERGE
            # =========================
            df_merge = pd.merge(
                df_base,
                df_txt,
                how="inner",
                on="estu_consecutivo"
            )

            print("      🔗 Registros cruzados:", len(df_merge))

            if len(df_merge) > 0:
                df_merge["archivo_origen"] = archivo
                df_merge["grupo"] = nombre_carpeta
                df_resultados.append(df_merge)

        except Exception as e:
            print("      ❌ Error leyendo archivo:", e)

# =========================
# 5. CONSOLIDAR Y GUARDAR
# =========================
if len(df_resultados) > 0:
    df_final = pd.concat(df_resultados, ignore_index=True)
    df_final.to_excel(SALIDA, index=False)
    print("\n✅ Archivo generado correctamente:")
    print(SALIDA)
    print("Total registros finales:", len(df_final))
else:
    print("\n⚠️ No hubo coincidencias para guardar.")

print("\n🏁 Proceso finalizado.")
