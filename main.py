import pandas as pd
import glob
import os

# ===============================
# FUNCIÓN PARA LEER MÚLTIPLES TXT
# ===============================
def cargar_txts(ruta_carpeta, separador=";"):
    archivos = glob.glob(os.path.join(ruta_carpeta, "*.txt"))
    dataframes = []

    print(f"\n📂 Leyendo archivos desde: {ruta_carpeta}")
    print(f"Archivos encontrados: {len(archivos)}")

    for archivo in archivos:
        try:
            df = pd.read_csv(archivo, sep=separador, encoding="utf-8", low_memory=False)
            print(f"✔️ Leído (utf-8): {archivo}")
            dataframes.append(df)

        except UnicodeDecodeError:
            df = pd.read_csv(archivo, sep=separador, encoding="latin-1", low_memory=False)
            print(f"✔️ Leído (latin-1): {archivo}")
            dataframes.append(df)

    if not dataframes:
        raise ValueError("⚠️ No se pudo leer ningún archivo TXT.")

    df_master = pd.concat(dataframes, ignore_index=True)
    print(f"✅ DataFrame consolidado: {df_master.shape}")

    return df_master


# ===============================
# FUNCIÓN LIMPIEZA DE LLAVES
# ===============================
def limpiar_llave(serie):
    return (
        serie.astype(str)
        .str.strip()
        .str.replace(".0", "", regex=False)
    )


# ===============================
# RUTAS
# ===============================
ruta_saber11 = r"D:\proyecto\Saber 11"
ruta_saberpro = r"D:\proyecto\Saber Pro"
ruta_cruce = r"D:\proyecto\Cruce Examen Saber 11 - Examen Saber Pro.txt"
ruta_conso = r"D:\proyecto\conso.xlsx"

# ===============================
# CARGA DE DATOS
# ===============================
df_saber11 = cargar_txts(ruta_saber11, separador=";")
df_saberpro = cargar_txts(ruta_saberpro, separador=";")

print("\n📂 Leyendo archivo de cruce...")
df_cruce = pd.read_csv(ruta_cruce, sep=";", encoding="utf-8", low_memory=False)
print(f"✅ Cruce cargado: {df_cruce.shape}")

print("\n📊 Leyendo conso.xlsx ...")
df_conso = pd.read_excel(ruta_conso)
print(f"✅ conso cargado: {df_conso.shape}")

# ===============================
# LIMPIEZA DE LLAVES
# ===============================
df_saber11["estu_consecutivo"] = limpiar_llave(df_saber11["estu_consecutivo"])
df_saberpro["estu_consecutivo"] = limpiar_llave(df_saberpro["estu_consecutivo"])
df_cruce["estu_consecutivo_sb11"] = limpiar_llave(df_cruce["estu_consecutivo_sb11"])
df_cruce["estu_consecutivo_sbpro"] = limpiar_llave(df_cruce["estu_consecutivo_sbpro"])
df_conso["EK"] = limpiar_llave(df_conso["EK"])

# ===============================
# MERGE 1: SABER 11 + CRUCE
# ===============================
print("\n🔗 Merge 1: Saber 11 ↔ Archivo Cruce...")
df_m1 = pd.merge(
    df_saber11,
    df_cruce,
    left_on="estu_consecutivo",
    right_on="estu_consecutivo_sb11",
    how="inner"
)

print(f"✅ Resultado Merge 1: {df_m1.shape}")

# ===============================
# MERGE 2: RESULTADO + SABER PRO
# ===============================
print("\n🔗 Merge 2: Resultado ↔ Saber Pro...")
df_m2 = pd.merge(
    df_m1,
    df_saberpro,
    left_on="estu_consecutivo_sbpro",
    right_on="estu_consecutivo",
    how="inner"
)

print(f"✅ Resultado Merge 2: {df_m2.shape}")

# ===============================
# MERGE 3: RESULTADO + CONSO
# ===============================
print("\n🔗 Merge 3: Resultado ↔ Conso...")
df_final = pd.merge(
    df_m2,
    df_conso,
    left_on="estu_consecutivo_sbpro",
    right_on="EK",
    how="inner"
)

print(f"✅ DataFrame final: {df_final.shape}")

# ===============================
# EXPORTACIÓN
# ===============================
print("\n💾 Exportando resultados...")

df_m1.to_excel(r"D:\proyecto\merge1_saber11_cruce.xlsx", index=False)
df_m2.to_excel(r"D:\proyecto\merge2_saber11_cruce_saberpro.xlsx", index=False)
df_final.to_excel(r"D:\proyecto\merge_final_conso.xlsx", index=False)

print("📁 Archivos generados:")
print("   - merge1_saber11_cruce.xlsx")
print("   - merge2_saber11_cruce_saberpro.xlsx")
print("   - merge_final_conso.xlsx")

print("\n🎉 Proceso finalizado correctamente.")
