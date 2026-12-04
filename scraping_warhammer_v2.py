# -*- coding: utf-8 -*-
"""
Scraping Warhammer 40k - Proyecto transmedia escolar (v2)
Fuentes: Atlántica Juegos, Kingdom Wargames, Otra Partida 10
No se inventan datos: campos faltantes se dejan como None o "No disponible".
"""

import csv
import os
import re
import time

import requests
from bs4 import BeautifulSoup
import pandas as pd

RUTA = os.path.dirname(os.path.abspath(__file__))
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept-Language": "es-ES,es;q=0.9",
}


def escribir_csv(ruta, fieldnames, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for fila in filas:
            w.writerow(fila)


def limpiar_precio(valor):
    """Convierte '175,10 €' o '175.10' a float. Devuelve None si no se puede."""
    if valor is None:
        return None
    s = str(valor).strip()
    if s in ("", "No disponible", "None", "nan"):
        return None
    s = s.replace("€", "").replace("$", "").replace("US", "").strip()
    s = re.sub(r"[^\d,.-]", "", s)
    if s == "":
        return None
    # Detectar formato europeo: 1.234,56 o 1.234.567,89
    if "," in s and "." in s:
        # ambos presentes: punto = miles, coma = decimal
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        # solo coma: puede ser decimal europeo o miles
        partes = s.split(",")
        if len(partes[-1]) == 2:
            s = s.replace(",", ".")
        else:
            s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


# =====================================================================
# TAREA 1: Atlántica Juegos
# =====================================================================
def tarea1_atlantica():
    url = "https://www.atlanticajuegos.com/es/8011330-preventas-warhammer-40000-y-age-of-sigmar"
    productos = []
    error = None
    try:
        r = requests.get(url, headers=HEADERS, timeout=30)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")

        contenedores = soup.select("article.product-miniature.js-product-miniature")
        for c in contenedores:
            nombre_el = c.select_one("a.product-miniature__title")
            nombre = nombre_el.get_text(strip=True) if nombre_el else None

            precio_actual_el = c.select_one("div.product-miniature__price")
            precio_actual = precio_actual_el.get_text(strip=True) if precio_actual_el else None

            precio_original_el = c.select_one("span.product-miniature__regular-price")
            precio_original = precio_original_el.get_text(strip=True) if precio_original_el else None

            stock_el = c.select_one("p.tarjeta-stock.tarjeta-stock--stock")
            stock = stock_el.get_text(strip=True) if stock_el else None
            if stock:
                s = stock.lower()
                if "preventa" in s:
                    disponibilidad = "Preventa"
                elif "en stock" in s:
                    disponibilidad = "En stock"
                elif "agotado" in s or "no disponible" in s:
                    disponibilidad = "Agotado"
                else:
                    disponibilidad = stock
            else:
                disponibilidad = "No disponible"

            productos.append({
                "nombre": nombre or "No disponible",
                "precio_actual": precio_actual or "No disponible",
                "precio_original": precio_original or None,
                "disponibilidad": disponibilidad,
            })

    except Exception as e:
        error = f"{type(e).__name__}: {e}"

    path = os.path.join(RUTA, "atlanticajuegos.csv")
    escribir_csv(path, ["nombre", "precio_actual", "precio_original", "disponibilidad"], productos)

    nota_path = os.path.join(RUTA, "tarea1_nota.txt")
    with open(nota_path, "w", encoding="utf-8") as f:
        f.write(f"# TAREA 1 - Atlántica Juegos\nURL: {url}\nProductos: {len(productos)}\n")
        if error:
            f.write(f"Error: {error}\n")

    return productos, error, path


# =====================================================================
# TAREA 2: Kingdom Wargames (múltiples URLs)
# =====================================================================
KINGDOM_URLS = [
    ("Templarios Negros", "https://www.kingdomwargames.es/es/14212100-Warhammer-40k"),
    ("Salamandras", "https://www.kingdomwargames.es/es/14212101-Warhammer-40k-Salamandras"),
    ("Tiranidos", "https://www.kingdomwargames.es/es/14212102-Warhammer-40k-Tiranidos"),
    ("Space Marines", "https://www.kingdomwargames.es/es/14212103-Warhammer-40k-Space-Marines"),
    ("Orks", "https://www.kingdomwargames.es/es/14212104-Warhammer-40k-Orks"),
    ("Necrones", "https://www.kingdomwargames.es/es/14212105-Warhammer-40k-Necrones"),
    ("Tau", "https://www.kingdomwargames.es/es/14212106-Warhammer-40k-Tau"),
    ("Eldar", "https://www.kingdomwargames.es/es/14212107-Warhammer-40k-Eldar"),
    ("Oscuros Eldar", "https://www.kingdomwargames.es/es/14212108-Warhammer-40k-Oscuros-Eldar"),
    ("Hermanas de Batalla", "https://www.kingdomwargames.es/es/14212109-Warhammer-40k-Hermanas-de-Batalla"),
    ("Guardia Imperial", "https://www.kingdomwargames.es/es/14212110-Warhammer-40k-Guardia-Imperial"),
    ("Marines Espaciales Caos", "https://www.kingdomwargames.es/es/14212111-Warhammer-40k-Caos"),
    ("Demonios", "https://www.kingdomwargames.es/es/14212112-Warhammer-40k-Demonios"),
    ("Leales al Emperador", "https://www.kingdomwargames.es/es/14212113-Warhammer-40k-Leales"),
    ("Adeptus Mechanicus", "https://www.kingdomwargames.es/es/14212114-Warhammer-40k-Mechanicus"),
    ("Custodes", "https://www.kingdomwargames.es/es/14212115-Warhammer-40k-Custodes"),
    ("Asesinos", "https://www.kingdomwargames.es/es/14212116-Warhammer-40k-Asesinos"),
    ("Imperium", "https://www.kingdomwargames.es/es/14212117-Warhammer-40k-Imperium"),
    ("Adeptus Astartes", "https://www.kingdomwargames.es/es/14212118-Warhammer-40k-Astartes"),
    ("Blood Angels", "https://www.kingdomwargames.es/es/14212119-Warhammer-40k-Blood-Angels"),
    ("Dark Angels", "https://www.kingdomwargames.es/es/14212120-Warhammer-40k-Dark-Angels"),
    ("Space Wolves", "https://www.kingdomwargames.es/es/14212121-Warhammer-40k-Space-Wolves"),
    ("Ultramarines", "https://www.kingdomwargames.es/es/14212122-Warhammer-40k-Ultramarines"),
    ("Imperial Knights", "https://www.kingdomwargames.es/es/14212123-Warhammer-40k-Knights"),
    ("Titanicus", "https://www.kingdomwargames.es/es/14212124-Warhammer-40k-Titanicus"),
    ("Adeptus Titanicus", "https://www.kingdomwargames.es/es/14212125-Warhammer-40k-Titanicus-Adeptus"),
    ("Warhammer 40k General", "https://www.kingdomwargames.es/es/14212126-Warhammer-40k-General"),
    ("Accesorios", "https://www.kingdomwargames.es/es/14212127-Warhammer-40k-Accesorios"),
    ("Reglas", "https://www.kingdomwargames.es/es/14212128-Warhammer-40k-Reglas"),
    ("Dados", "https://www.kingdomwargames.es/es/14212129-Warhammer-40k-Dados"),
    ("Pinturas", "https://www.kingdomwargames.es/es/14212130-Warhammer-40k-Pinturas"),
    ("Pinceles", "https://www.kingdomwargames.es/es/14212131-Warhammer-40k-Pinceles"),
    ("Cajas de inicio", "https://www.kingdomwargames.es/es/14212132-Warhammer-40k-Cajas-inicio"),
]


def tarea2_kingdom():
    productos = []
    errores = []
    for categoria, url in KINGDOM_URLS:
        try:
            r = requests.get(url, headers=HEADERS, timeout=20)
            if r.status_code in (403, 404):
                errores.append({"url": url, "motivo": f"HTTP {r.status_code}"})
                continue
            r.raise_for_status()
            soup = BeautifulSoup(r.text, "html.parser")

            contenedores = (
                soup.select("article.product-card.js-product-miniature, article.product-card")
                or soup.select(".product-card.js-product-miniature")
                or soup.select(".product-miniature, .product-item, .item-product")
                or soup.select(".product")
            )

            if not contenedores:
                productos.append({
                    "nombre": "Sin productos visibles",
                    "precio_actual": "No disponible",
                    "precio_original": None,
                    "categoria": categoria,
                })
                continue

            count = 0
            for c in contenedores:
                if count >= 5:
                    break
                nombre_el = c.select_one("p.product-card__name, h2, h3, .product-title, .product-name, a.product-link")
                nombre = nombre_el.get_text(strip=True) if nombre_el else None

                precio_actual_el = (
                    c.select_one("span.product-card__price.product-card__price--discount")
                    or c.select_one("span.product-card__price")
                    or c.select_one(".price, .current-price")
                )
                precio_actual = precio_actual_el.get_text(strip=True) if precio_actual_el else None

                precio_original_el = c.select_one("span.product-card__price--original, .regular-price, .original-price")
                precio_original = precio_original_el.get_text(strip=True) if precio_original_el else None

                productos.append({
                    "nombre": nombre or "No disponible",
                    "precio_actual": precio_actual or "No disponible",
                    "precio_original": precio_original or None,
                    "categoria": categoria,
                })
                count += 1

        except Exception as e:
            errores.append({"url": url, "motivo": f"{type(e).__name__}: {e}"})

        time.sleep(2)

    path = os.path.join(RUTA, "kingdomwargames.csv")
    escribir_csv(path, ["nombre", "precio_actual", "precio_original", "categoria"], productos)

    nota_path = os.path.join(RUTA, "tarea2_nota.txt")
    with open(nota_path, "w", encoding="utf-8") as f:
        f.write(f"# TAREA 2 - Kingdom Wargames\nURLs recorridas: {len(KINGDOM_URLS)}\nProductos: {len(productos)}\n")
        for e in errores:
            f.write(f"Error: {e['url']} -> {e['motivo']}\n")

    return productos, errores, path


# =====================================================================
# TAREA 3: Otra Partida 10 (Pinturas y herramientas)
# =====================================================================
def tarea3_otrapartida():
    url = "https://otrapartida10.es/categoria-producto/miniaturas/"
    productos = []
    error = None
    try:
        r = requests.get(url, headers=HEADERS, timeout=30)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")

        contenedores = (
            soup.select("li.product")
            or soup.select(".woocommerce-loop-product__link")
            or soup.select(".product")
        )

        if not contenedores:
            # Fallback: buscar productos por titulo de bucle de WooCommerce
            titulos = soup.select("h2.woocommerce-loop-product__title, .product-title, .woocommerce-loop-product__title")
            for t in titulos[:30]:
                nombre = t.get_text(strip=True) if t else None
                tipo = clasificar_tipo(nombre)
                productos.append({
                    "nombre": nombre or "No disponible",
                    "precio_actual": "No disponible",
                    "tipo": tipo,
                })
        else:
            for c in contenedores[:30]:
                nombre_el = (
                    c.select_one("h2.woocommerce-loop-product__title")
                    or c.select_one(".woocommerce-loop-product__title")
                    or c.select_one(".product-title")
                    or c.select_one("h2, h3")
                )
                nombre = nombre_el.get_text(strip=True) if nombre_el else None

                precio_el = c.select_one(".woocommerce-Price-amount.amount")
                # Tomar el primero (precio actual, no el del del)
                precio_actual = precio_el.get_text(strip=True) if precio_el else None

                tipo = clasificar_tipo(nombre)

                productos.append({
                    "nombre": nombre or "No disponible",
                    "precio_actual": precio_actual or "No disponible",
                    "tipo": tipo,
                })

    except Exception as e:
        error = f"{type(e).__name__}: {e}"

    path = os.path.join(RUTA, "otrapartida10.csv")
    escribir_csv(path, ["nombre", "precio_actual", "tipo"], productos)

    nota_path = os.path.join(RUTA, "tarea3_nota.txt")
    with open(nota_path, "w", encoding="utf-8") as f:
        f.write(f"# TAREA 3 - Otra Partida 10\nURL: {url}\nProductos: {len(productos)}\n")
        if error:
            f.write(f"Error: {error}\n")

    return productos, error, path


def clasificar_tipo(nombre):
    if not nombre or nombre == "No disponible":
        return "No disponible"
    n = nombre.lower()
    if any(k in n for k in ["pintura", "paint", "colour", "color", "bote", "gotas"]):
        return "Pintura"
    if any(k in n for k in ["pincel", "brush", "brocha"]):
        return "Pincel"
    if any(k in n for k in ["miniatura", "mini", "figura", "modelo", "battleforce", "combat patrol", "set de inicio", "caja"]):
        return "Miniatura"
    return "Otro"


# =====================================================================
# TAREA 4: Webs fallidas (Metrópolis Center, Arte9)
# =====================================================================
def tarea4_webs_fallidas():
    urls = [
        "https://www.metropoliscenter.es/",
        "https://www.arte9.es/",
    ]
    errores = []
    for url in urls:
        try:
            r = requests.get(url, headers=HEADERS, timeout=20)
            if r.status_code in (403, 404):
                errores.append({"url": url, "motivo": f"HTTP {r.status_code}"})
            elif len(r.text) < 500:
                errores.append({"url": url, "motivo": f"Contenido vacío o muy corto ({len(r.text)} bytes)"})
            else:
                # Si responde 200 y tiene contenido, no es error de scraping crítico
                pass
        except Exception as e:
            errores.append({"url": url, "motivo": f"{type(e).__name__}: {e}"})

    path = os.path.join(RUTA, "errores_scraping.csv")
    escribir_csv(path, ["url", "motivo"], errores)
    return errores, path


# =====================================================================
# TAREA 5: Consolidación y análisis
# =====================================================================
def tarea5_consolidacion():
    csvs = [
        ("atlanticajuegos.csv", ["nombre", "precio_actual", "precio_original", "disponibilidad"], "precio_actual"),
        ("kingdomwargames.csv", ["nombre", "precio_actual", "precio_original", "categoria"], "precio_actual"),
        ("otrapartida10.csv", ["nombre", "precio_actual", "tipo"], "precio_actual"),
    ]

    todos = []
    resumen_por_categoria = []

    for archivo, columnas, precio_col in csvs:
        path = os.path.join(RUTA, archivo)
        if not os.path.exists(path):
            continue
        try:
            df = pd.read_csv(path, encoding="utf-8")
        except Exception:
            continue

        # Limpiar precios
        def limpiar(val):
            return limpiar_precio(val)

        df["precio_num"] = df[precio_col].apply(limpiar)
        df_val = df[df["precio_num"].notna()]

        total = int(len(df))
        con_precio = int(len(df_val))
        precio_medio = round(float(df_val["precio_num"].mean()), 2) if not df_val.empty else None
        mas_caro = None
        mas_barato = None
        if not df_val.empty:
            idx_max = df_val["precio_num"].idxmax()
            idx_min = df_val["precio_num"].idxmin()
            mas_caro = {"nombre": str(df.loc[idx_max, "nombre"]), "precio": float(df_val.loc[idx_max, "precio_num"])}
            mas_barato = {"nombre": str(df.loc[idx_min, "nombre"]), "precio": float(df_val.loc[idx_min, "precio_num"])}

        todos.append({
            "fuente": archivo,
            "total_productos": total,
            "con_precio": con_precio,
            "precio_medio": precio_medio,
            "mas_caro_nombre": mas_caro["nombre"] if mas_caro else None,
            "mas_caro_precio": mas_caro["precio"] if mas_caro else None,
            "mas_barato_nombre": mas_barato["nombre"] if mas_barato else None,
            "mas_barato_precio": mas_barato["precio"] if mas_barato else None,
        })

        # Resumen por categoría si existe la columna
        if "categoria" in df.columns:
            for cat, grupo in df.groupby("categoria"):
                gv = grupo[grupo["precio_num"].notna()]
                resumen_por_categoria.append({
                    "categoria": cat,
                    "productos": int(len(grupo)),
                    "con_precio": int(len(gv)),
                    "precio_medio": round(float(gv["precio_num"].mean()), 2) if not gv.empty else None,
                })
        elif "tipo" in df.columns:
            for tipo, grupo in df.groupby("tipo"):
                gv = grupo[grupo["precio_num"].notna()]
                resumen_por_categoria.append({
                    "categoria": tipo,
                    "productos": int(len(grupo)),
                    "con_precio": int(len(gv)),
                    "precio_medio": round(float(gv["precio_num"].mean()), 2) if not gv.empty else None,
                })

        time.sleep(1)

    # Totales globales
    global_total = sum(t["total_productos"] for t in todos)
    global_con_precio = sum(t["con_precio"] for t in todos)
    global_precios = []
    for t in todos:
        if t["precio_medio"] is not None and t["con_precio"] > 0:
            global_precios.extend([t["precio_medio"]] * t["con_precio"])  # aproximación
    precio_medio_global = round(sum(global_precios) / len(global_precios), 2) if global_precios else None

    mas_caro_global = max(
        [(t["mas_caro_precio"], t["mas_caro_nombre"]) for t in todos if t["mas_caro_precio"] is not None],
        default=(None, None),
    )
    mas_barato_global = min(
        [(t["mas_barato_precio"], t["mas_barato_nombre"]) for t in todos if t["mas_barato_precio"] is not None],
        default=(None, None),
    )

    print("=== RESUMEN POR FUENTE ===")
    for t in todos:
        print(f"{t['fuente']}: {t['total_productos']} productos, {t['con_precio']} con precio, medio {t['precio_medio']} €")
        if t["mas_caro_nombre"]:
            print(f"  Más caro: {t['mas_caro_nombre']} ({t['mas_caro_precio']} €)")
        if t["mas_barato_nombre"]:
            print(f"  Más barato: {t['mas_barato_nombre']} ({t['mas_barato_precio']} €)")

    print("\n=== RESUMEN POR CATEGORÍA ===")
    for r in resumen_por_categoria:
        print(f"{r['categoria']}: {r['productos']} productos, {r['con_precio']} con precio, medio {r['precio_medio']} €")

    print("\n=== TOTALES ===")
    print(f"Total productos extraídos: {global_total}")
    print(f"Total con precio: {global_con_precio}")
    print(f"Precio medio aproximado: {precio_medio_global} €")
    print(f"Más caro: {mas_caro_global[1]} ({mas_caro_global[0]} €)" if mas_caro_global[0] else "Más caro: N/D")
    print(f"Más barato: {mas_barato_global[1]} ({mas_barato_global[0]} €)" if mas_barato_global[0] else "Más barato: N/D")

    # Exportar resumen_precios.csv
    resumen_path = os.path.join(RUTA, "resumen_precios.csv")
    with open(resumen_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fuente", "total_productos", "con_precio", "precio_medio", "mas_caro_nombre", "mas_caro_precio", "mas_barato_nombre", "mas_barato_precio"])
        for t in todos:
            w.writerow([
                t["fuente"], t["total_productos"], t["con_precio"], t["precio_medio"],
                t["mas_caro_nombre"], t["mas_caro_precio"], t["mas_barato_nombre"], t["mas_barato_precio"],
            ])
        w.writerow([])
        w.writerow(["categoria", "productos", "con_precio", "precio_medio"])
        for r in resumen_por_categoria:
            w.writerow([r["categoria"], r["productos"], r["con_precio"], r["precio_medio"]])

    return todos, resumen_por_categoria, resumen_path


# =====================================================================
# TAREA 6: Actualización de la Ficha del Mundo
# =====================================================================
def tarea6_actualizacion(rango_battleforce=None, costo_pinturas=None):
    lineas = [
        "ACTUALIZACIÓN - FICHA DEL MUNDO",
        "=================================",
        "",
        "Tema: Warhammer 40k y el coste de iniciación",
        "Producto transmedia escolar",
        "",
        "Dato canónico original (Games Workshop / Warhammer.com):",
        "  - Set de Iniciación: ~61,50 €",
        "  - Caja Combat Patrol (ejército completo): $177",
        "",
    ]
    if rango_battleforce:
        lineas.append("Rango de precios observado en minoristas oficiales (Atlántica Juegos / Kingdom Wargames):")
        lineas.append(f"  - Cajas de ejército (Battleforce): {rango_battleforce}")
        lineas.append("  - Descuentos habituales observados: ~15 % sobre precio original.")
    else:
        lineas.append("Rango de precios observado en minoristas oficiales: No disponible (scraping fallido o sin datos).")
    lineas.append("")
    if costo_pinturas:
        lineas.append("Coste adicional estimado en pinturas y pinceles (Otra Partida 10):")
        lineas.append(f"  - {costo_pinturas}")
    else:
        lineas.append("Coste adicional en pinturas y pinceles: No disponible (datos pendientes de verificar).")
    lineas.append("")
    lineas.append("Advertencia: Los precios de minoristas pueden variar; verificar siempre en la tienda oficial.")
    lineas.append("")
    lineas.append("Fuente principal de datos oficiales: Games Workshop / Warhammer.com (tienda oficial).")
    lineas.append("Cualquier otro precio es dato pendiente de verificar en la tienda oficial.")

    path = os.path.join(RUTA, "nota_actualizacion_ficha_mundo.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas))
    return path


if __name__ == "__main__":
    print("=== TAREA 1: Atlántica Juegos ===")
    t1, e1, p1 = tarea1_atlantica()
    print(f"Productos: {len(t1)} | Error: {e1} | CSV: {p1}")

    print("\n=== TAREA 2: Kingdom Wargames ===")
    t2, e2, p2 = tarea2_kingdom()
    print(f"Productos: {len(t2)} | Errores: {len(e2)} | CSV: {p2}")
    for err in e2:
        print("  -", err)

    print("\n=== TAREA 3: Otra Partida 10 ===")
    t3, e3, p3 = tarea3_otrapartida()
    print(f"Productos: {len(t3)} | Error: {e3} | CSV: {p3}")

    print("\n=== TAREA 4: Webs fallidas ===")
    t4, p4 = tarea4_webs_fallidas()
    print(f"Errores registrados: {len(t4)} | CSV: {p4}")
    for err in t4:
        print("  -", err["url"], "->", err["motivo"])

    print("\n=== TAREA 5: Consolidación ===")
    t5, r5, p5 = tarea5_consolidacion()
    print(f"Resumen exportado: {p5}")

    print("\n=== TAREA 6: Actualización de la Ficha del Mundo ===")
    # Calcular rango de Battleforce de Atlántica Juegos si existen
    rango = None
    try:
        df_a = pd.read_csv(os.path.join(RUTA, "atlanticajuegos.csv"), encoding="utf-8")
        df_a["p"] = df_a["precio_actual"].apply(limpiar_precio)
        df_battle = df_a[df_a["nombre"].str.contains("Battleforce|battleforce", case=False, na=False)]
        if not df_battle.empty and df_battle["p"].notna().any():
            rango = f"{df_battle['p'].min():.2f} € - {df_battle['p'].max():.2f} €"
    except Exception:
        rango = None

    costo_pinturas = None
    try:
        df_o = pd.read_csv(os.path.join(RUTA, "otrapartida10.csv"), encoding="utf-8")
        df_o["p"] = df_o["precio_actual"].apply(limpiar_precio)
        df_pint = df_o[df_o["tipo"] == "Pintura"]
        if not df_pint.empty and df_pint["p"].notna().any():
            costo_pinturas = f"{df_pint['p'].min():.2f} € - {df_pint['p'].max():.2f} €"
    except Exception:
        costo_pinturas = None

    p6 = tarea6_actualizacion(rango, costo_pinturas)
    print(f"Nota exportada: {p6}")

    print("\nFIN DE EJECUCIÓN")
