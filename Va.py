# ============================================
# MODELO DE VALOR AGREGADO - VERSION DEPURADA
# (SIN COMUNICACION ESCRITA)
# ============================================

import pandas as pd
import statsmodels.api as sm


# ============================================
# 1. CARGAR DATOS
# ============================================

ARCHIVO = "datos_programa_zscorepost2014.xlsx"

df = pd.read_excel(ARCHIVO)

print("====================================")
print("ARCHIVO:", ARCHIVO)
print("Dimensiones:", df.shape)
print("====================================")


# ============================================
# 2. DEFINIR MODULOS (SIN COMUNICACION)
# ============================================

modulos = {

    "lectura": {
        "z11": "Z11_lectura",
        "zpro": "ZPro_lectura"
    },

    "razonamiento": {
        "z11": "Z11_matematicas",
        "zpro": "ZPro_razonamiento"
    },

    "ingles": {
        "z11": "Z11_ingles",
        "zpro": "ZPro_ingles"
    },

    "ciudadanas": {
        "z11": "Z11_sociales",
        "zpro": "ZPro_ciudadanas"
    }
}


# ============================================
# 3. VALIDAR COLUMNAS
# ============================================

print("\nValidando columnas...")

columnas_faltantes = []

for m in modulos:

    for campo in modulos[m].values():

        if campo not in df.columns:
            columnas_faltantes.append(campo)


if columnas_faltantes:

    print("❌ FALTAN COLUMNAS:")
    for c in columnas_faltantes:
        print("   -", c)

    raise SystemExit("Corrige el archivo antes de continuar")


print("✅ Todas las columnas requeridas existen")


# ============================================
# 4. VALOR AGREGADO BRUTO
# ============================================

print("\nCalculando VA Bruto...")

for m, vars in modulos.items():

    df[f"VA_bruto_{m}"] = df[vars["zpro"]] - df[vars["z11"]]


print("✅ VA Bruto calculado")


# ============================================
# 5. REGRESIONES
# ============================================

print("\nAjustando modelos de regresión...")

modelos = {}
resumen_modelos = []


for m, vars in modulos.items():

    z11 = vars["z11"]
    zpro = vars["zpro"]

    datos_validos = df[[z11, zpro]].dropna()

    n = len(datos_validos)

    if n < 10:

        print(f"⚠️ {m}: muestra pequeña (n={n})")
        continue


    X = sm.add_constant(datos_validos[z11])
    Y = datos_validos[zpro]

    modelo = sm.OLS(Y, X).fit()

    modelos[m] = modelo

    resumen_modelos.append({
        "modulo": m,
        "n": n,
        "r2": modelo.rsquared,
        "beta": modelo.params[z11],
        "pvalue": modelo.pvalues[z11]
    })


    print(f"\n📘 Módulo: {m}")
    print("Casos usados:", n)
    print("R²:", round(modelo.rsquared, 3))


# ============================================
# 6. VALOR AGREGADO INDIVIDUAL
# ============================================

print("\nCalculando VA Individual...")

for m, modelo in modelos.items():

    z11 = modulos[m]["z11"]
    zpro = modulos[m]["zpro"]

    mask = df[[z11, zpro]].notna().all(axis=1)

    X = sm.add_constant(df.loc[mask, z11])

    esperado = modelo.predict(X)

    df.loc[mask, f"VA_res_{m}"] = df.loc[mask, zpro] - esperado


print("✅ VA Individual generado")


# ============================================
# 7. VALOR AGREGADO INSTITUCIONAL
# ============================================

print("\nCalculando VA Institucional...")

va_inst = []

for m in modelos:

    col = f"VA_res_{m}"

    tabla = (
        df
        .groupby("inst_nombre_institucion")[col]
        .agg(["mean", "count"])
        .reset_index()
    )

    tabla["modulo"] = m

    tabla = tabla.rename(columns={
        "mean": "VA_institucional",
        "count": "n_estudiantes"
    })

    va_inst.append(tabla)


va_inst_final = pd.concat(va_inst, ignore_index=True)


# ============================================
# 8. EXPORTAR
# ============================================

df.to_excel("VA_individual_finalpost2014.xlsx", index=False)

va_inst_final.to_excel("VA_institucional_finalPost2014.xlsx", index=False)

pd.DataFrame(resumen_modelos).to_excel(
    "resumen_modelosPost2014.xlsx",
    index=False
)


print("\n====================================")
print("PROCESO FINALIZADO CORRECTAMENTE")
print("Archivos generados:")
print(" - VA_individual_finalAnt2014.xlsx")
print(" - VA_institucional_finalAnt2014.xlsx")
print(" - resumen_modelosAnt2014.xlsx")
print("====================================")
