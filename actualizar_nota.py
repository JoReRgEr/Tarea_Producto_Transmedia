import pandas as pd
import os
import sys

RUTA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RUTA)
from scraping_warhammer_v2 import limpiar_precio, tarea6_actualizacion

# Rango de precios en Atlántica Juegos
rango = None
try:
    df_a = pd.read_csv(os.path.join(RUTA, "atlanticajuegos.csv"), encoding="utf-8")
    df_a["p"] = df_a["precio_actual"].apply(limpiar_precio)
    df_val = df_a[df_a["p"].notna()]
    if not df_val.empty:
        rango = f"{df_val['p'].min():.2f} € - {df_val['p'].max():.2f} €"
except Exception as e:
    print("Error rango:", e)

# Rango de pinturas en Otra Partida 10
costo_pinturas = None
try:
    df_o = pd.read_csv(os.path.join(RUTA, "otrapartida10.csv"), encoding="utf-8")
    df_o["p"] = df_o["precio_actual"].apply(limpiar_precio)
    df_pint = df_o[df_o["tipo"] == "Pintura"]
    if not df_pint.empty and df_pint["p"].notna().any():
        costo_pinturas = f"{df_pint['p'].min():.2f} € - {df_pint['p'].max():.2f} €"
except Exception as e:
    print("Error pinturas:", e)

print("Rango:", rango)
print("Pinturas:", costo_pinturas)

p6 = tarea6_actualizacion(rango, costo_pinturas)
print("Nota guardada:", p6)
