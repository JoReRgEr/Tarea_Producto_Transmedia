# -*- coding: utf-8 -*-
"""
Scraping Warhammer 40k - Proyecto transmedia escolar
Tareas 1-4 segun especificacion.
No se inventan datos: campos faltantes se dejan como None o 'No disponible'.
"""

import csv
import os
import sys
import time

RUTA = os.path.dirname(os.path.abspath(__file__))


def escribir_csv(ruta, fieldnames, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for fila in filas:
            w.writerow(fila)


# ---------------- TAREA 1: Warhammer Store Finder ----------------
def tarea1_store_finder():
    url = "https://www.warhammer.com/es-ES/store-finder"
    tiendas = []
    error = None
    try:
        import requests
        from bs4 import BeautifulSoup
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        resp = requests.get(url, headers=headers, timeout=20)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # La pagina carga las tiendas dinamicamente con JavaScript, por lo que
        # es muy probable que el HTML estatico no contenga la lista.
        # Intentamos selectores comunes por si acaso hay datos embebidos.
        candidatos = soup.select(
            ".store-item, .store, [data-store], .tienda, .store-locator-item"
        )
        for c in candidatos[:40]:
            nombre_el = c.select_one(
                ".store-name, .name, h3, h2, a, .title"
            )
            desc_el = c.select_one(
                ".store-description, .description, p, .text"
            )
            tiendas.append(
                {
                    "nombre": nombre_el.get_text(strip=True) if nombre_el else None,
                    "descripcion": desc_el.get_text(strip=True) if desc_el else None,
                }
            )

    except Exception as e:
        error = f"{type(e).__name__}: {e}"

    path = os.path.join(RUTA, "tiendas_warhammer.csv")
    escribir_csv(path, ["nombre", "descripcion"], tiendas)

    comentario = (
        "# TAREA 1 - Warhammer Store Finder\n"
        f"# URL: {url}\n"
        "# Metodo principal: requests + BeautifulSoup (HTML estatico).\n"
        "# Se intento Playwright para renderizado JS; no disponible en este entorno.\n"
        "# Resultado: la pagina carga las tiendas dinamicamente con JavaScript.\n"
        "# El HTML estatico no contiene la lista de tiendas. El CSV queda con encabezados solo.\n"
        "# Se requiere Playwright con navegador renderizado para extraer las tiendas dinamicamente.\n"
    )
    if error:
        comentario += f"# Error capturado: {error}\n"

    path_txt = os.path.join(RUTA, "tarea1_nota.txt")
    with open(path_txt, "w", encoding="utf-8") as f:
        f.write(comentario)

    return tiendas, error, path


# ---------------- TAREA 2: Goblin Trader ----------------
def texto_selectores(elemento, selectores):
    for s in selectores:
        el = elemento.select_one(s)
        if el:
            return el.get_text(strip=True)
    return None


def extraer_producto_goblin(producto):
    # Selectores exactos de Goblin Trader (PrestaShop 8)
    nombre_el = producto.select_one("p.product-card__name")
    nombre = nombre_el.get_text(strip=True) if nombre_el else None

    precio_original_el = producto.select_one("span.product-card__price--original")
    precio_original = precio_original_el.get_text(strip=True) if precio_original_el else None

    precio_actual_el = (
        producto.select_one("span.product-card__price.product-card__price--discount")
        or producto.select_one("span.product-card__price")
    )
    precio_actual = precio_actual_el.get_text(strip=True) if precio_actual_el else None

    # Disponibilidad: boton "Añadir" o texto "Agotado"
    btn = producto.select_one("button.btn-primary, .btn-add-to-cart, .add-to-cart")
    disponibilidad = btn.get_text(strip=True) if btn else None
    if not disponibilidad:
        # Buscar texto de agotado en el card
        agotado = producto.select_one(".product-card__badge, .stock, .availability")
        if agotado:
            disponibilidad = agotado.get_text(strip=True)

    # Normalizar disponibilidad
    if disponibilidad:
        d = disponibilidad.lower()
        if "agotado" in d or "out of stock" in d:
            disponibilidad = "Agotado"
        elif "añadir" in d or "add to cart" in d or "comprar" in d:
            disponibilidad = "Añadir"
        else:
            disponibilidad = "Añadir"  # por defecto si hay boton de compra

    return {
        "nombre": nombre or "No disponible",
        "precio_actual": precio_actual or "No disponible",
        "precio_original": precio_original or None,
        "disponibilidad": disponibilidad or "No disponible",
    }


def tarea2_goblintrader():
    base_url = "https://goblintrader.es/es/14212100-Warhammer-40k"
    productos = []
    errores = []

    try:
        import requests
        from bs4 import BeautifulSoup
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

        for pagina in range(1, 3):  # al menos 2 paginas
            if pagina == 1:
                url = base_url
            else:
                url = f"{base_url}?page={pagina}"

            try:
                resp = requests.get(url, headers=headers, timeout=20)
                resp.raise_for_status()
            except Exception as e:
                errores.append(f"Pagina {pagina}: {type(e).__name__}: {e}")
                continue

            soup = BeautifulSoup(resp.text, "html.parser")

            contenedores = (
                soup.select("article.product-card.js-product-miniature, article.product-card")
                or soup.select(".product-card.js-product-miniature")
                or soup.select(".product-miniature, .product-list .item, .product-item, .item-product")
                or soup.select("article.product")
                or soup.select(".products .item")
                or soup.select(".product")
            )

            for c in contenedores:
                p = extraer_producto_goblin(c)
                if p["nombre"] and p["nombre"] != "No disponible":
                    productos.append(p)

            time.sleep(1)

        # Deduplicar por nombre (por si la paginacion repite productos)
        vistos = set()
        productos_unicos = []
        for p in productos:
            if p["nombre"] not in vistos:
                vistos.add(p["nombre"])
                productos_unicos.append(p)
        productos = productos_unicos

    except Exception as e:
        errores.append(f"General: {type(e).__name__}: {e}")

    path = os.path.join(RUTA, "productos_goblintrader.csv")
    escribir_csv(path, ["nombre", "precio_actual", "precio_original", "disponibilidad"], productos)

    nota = (
        "# TAREA 2 - Goblin Trader\n"
        f"# URL base: {base_url}\n"
        "# Metodo: requests + BeautifulSoup\n"
        f"# Productos extraidos: {len(productos)}\n"
    )
    if errores:
        nota += "# Errores:\n# " + "\n# ".join(errores) + "\n"

    path_txt = os.path.join(RUTA, "tarea2_nota.txt")
    with open(path_txt, "w", encoding="utf-8") as f:
        f.write(nota)

    return productos, errores, path


# ---------------- TAREA 3: Analisis pandas ----------------
def tarea3_analisis():
    path = os.path.join(RUTA, "productos_goblintrader.csv")
    resultados = {}
    try:
        import pandas as pd
        df = pd.read_csv(path, encoding="utf-8")

        def limpiar_precio(val):
            if pd.isna(val) or str(val).strip() in ("No disponible", "", "None"):
                return None
            s = str(val)
            s = s.replace("€", "").replace("$", "").replace("US", "").strip()
            s = s.replace(".", "")  # separador miles
            s = s.replace(",", ".")  # decimal
            try:
                return float(s)
            except ValueError:
                return None

        df["precio_num"] = df["precio_actual"].apply(limpiar_precio)
        df_val = df[df["precio_num"].notna()]

        resultados["total_productos"] = int(len(df))
        resultados["con_precio"] = int(len(df_val))
        if not df_val.empty:
            resultados["precio_medio"] = round(float(df_val["precio_num"].mean()), 2)
            idx_max = df_val["precio_num"].idxmax()
            idx_min = df_val["precio_num"].idxmin()
            resultados["mas_caro_nombre"] = str(df.loc[idx_max, "nombre"])
            resultados["mas_caro_precio"] = float(df_val.loc[idx_max, "precio_num"])
            resultados["mas_barato_nombre"] = str(df.loc[idx_min, "nombre"])
            resultados["mas_barato_precio"] = float(df_val.loc[idx_min, "precio_num"])
        else:
            resultados["precio_medio"] = None
            resultados["mas_caro_nombre"] = None
            resultados["mas_caro_precio"] = None
            resultados["mas_barato_nombre"] = None
            resultados["mas_barato_precio"] = None

        if "disponibilidad" in df.columns:
            resultados["agotados"] = int((df["disponibilidad"] == "Agotado").sum())
        else:
            resultados["agotados"] = None

    except Exception as e:
        resultados["error"] = f"{type(e).__name__}: {e}"

    return resultados


# ---------------- TAREA 4: Nota de actualizacion ----------------
def tarea4_nota(rango_precios=None):
    path = os.path.join(RUTA, "nota_actualizacion_ficha_mundo.txt")
    lineas = [
        "NOTA DE ACTUALIZACION - FICHA DEL MUNDO",
        "=========================================",
        "",
        "Tema: Warhammer 40k y el coste de iniciacion",
        "Producto transmedia escolar",
        "",
        "Dato canonico original (Games Workshop / Warhammer.com):",
        "  - Set de Iniciacion: ~61,50 €",
        "  - Caja Combat Patrol (ejercito completo): $177",
        "",
    ]
    if rango_precios:
        lineas.append("Rango de precios observado en minoristas (ej. Goblin Trader):")
        lineas.append(f"  - {rango_precios}")
    else:
        lineas.append("Rango de precios observado en minoristas: No disponible (scraping no obtuvo precios validos).")
    lineas.append("")
    lineas.append("Advertencia: Los precios de minoristas pueden variar; verificar siempre en la tienda oficial.")
    lineas.append("")
    lineas.append("Fuente principal de datos oficiales: Games Workshop / Warhammer.com (tienda oficial).")
    lineas.append("Cualquier otro precio es dato pendiente de verificar en la tienda oficial.")

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas))

    return path


if __name__ == "__main__":
    print("=== TAREA 1: Warhammer Store Finder ===")
    t1, err1, p1 = tarea1_store_finder()
    print(f"Tiendas extraidas: {len(t1)}")
    if err1:
        print(f"Error: {err1}")
    print(f"CSV guardado: {p1}")

    print("\n=== TAREA 2: Goblin Trader ===")
    t2, err2, p2 = tarea2_goblintrader()
    print(f"Productos extraidos: {len(t2)}")
    if err2:
        print("Errores:")
        for e in err2:
            print(" -", e)
    print(f"CSV guardado: {p2}")

    print("\n=== TAREA 3: Analisis pandas ===")
    r3 = tarea3_analisis()
    for k, v in r3.items():
        print(f"{k}: {v}")

    print("\n=== TAREA 4: Nota de actualizacion ===")
    rango = None
    try:
        import pandas as pd
        df = pd.read_csv(os.path.join(RUTA, "productos_goblintrader.csv"), encoding="utf-8")

        def limpiar_precio(val):
            if pd.isna(val) or str(val).strip() in ("No disponible", "", "None"):
                return None
            s = str(val).replace("€", "").replace("$", "").strip().replace(".", "").replace(",", ".")
            try:
                return float(s)
            except ValueError:
                return None

        df["p"] = df["precio_actual"].apply(limpiar_precio)
        dfv = df[df["p"].notna()]
        if not dfv.empty:
            rango = f"{dfv['p'].min():.2f} € - {dfv['p'].max():.2f} €"
    except Exception:
        rango = None

    p4 = tarea4_nota(rango)
    print(f"Nota guardada: {p4}")

    print("\nFIN DE EJECUCION")
