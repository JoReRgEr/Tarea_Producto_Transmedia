# -*- coding: utf-8 -*-
"""
Script de organización del proyecto transmedia Warhammer 40k.
Crea estructura de carpetas, mueve archivos y prepara entorno GitHub.
"""
import os
import shutil
import stat

RUTA = os.path.dirname(os.path.abspath(__file__))

# =====================================================================
# TAREA 2: Crear estructura de carpetas
# =====================================================================
CARPETAS = [
    "01_Base_de_Datos_y_Scraping",
    "02_Contenido_Transmedia",
    "03_Ficha_Tecnica",
    "04_Recursos_Visuales",
    "05_Documentacion",
]

for carpeta in CARPETAS:
    path = os.path.join(RUTA, carpeta)
    os.makedirs(path, exist_ok=True)
    print(f"[OK] Carpeta creada: {carpeta}/")

# =====================================================================
# TAREA 3: Mover archivos según tipo
# =====================================================================

# Archivos de scraping y datos -> 01_Base_de_Datos_y_Scraping
archivos_scraping = [
    # CSV
    "atlanticajuegos.csv",
    "errores_scraping.csv",
    "kingdomwargames.csv",
    "otrapartida10.csv",
    "productos_goblintrader.csv",
    "resumen_precios.csv",
    "tiendas_warhammer.csv",
    # Scripts Python
    "scraping_warhammer.py",
    "scraping_warhammer_v2.py",
    "actualizar_nota.py",
    # HTML raw de scraping
    "atlantica_raw.html",
    "goblin_raw.html",
    "otrapartida_raw.html",
    # Notas temporales de scraping
    "tarea1_nota.txt",
    "tarea2_nota.txt",
    "tarea3_nota.txt",
]

# Contenido transmedia -> 02_Contenido_Transmedia
archivos_transmedia = [
    # Markdown
    "Guion Reel 45s - Warhammer 40K.md",
    "Tarea_El_producto_Transmedia.md",
    # Texto guía
    "guia_compras_inteligentes.txt",
    # HTML funcionales (landing y simulador)
    "landing_page.html",
    "simulador_costes.html",
    # PDF fuente del ejercicio
    "ejercicio_un_hallazgo_un_mundo_transmedia_aula.pdf",
    # Plantillas HTML de piezas
    "Guia_Compras_Warhammer40k.html",
    "Plantilla en blanco - Mapa del mundo (2).html",
    "Plantilla_transmedia_A4.html",
]

# Ficha técnica -> 03_Ficha_Tecnica
archivos_ficha = [
    "ficha_tecnica.ipynb",
]

# Recursos visuales -> 04_Recursos_Visuales
archivos_visuales = [
    "ONLY WAR.jpg",
    "Grimdark Miniature Painting - 4 Dec 2026, 1.01 pm.mp4",
    "Grimdark Miniature Painting - 4 Dec 2026, 1.02 pm.mp4",
    "Grimdark Miniature Painting - 4 Dec 2026, 1.06 pm.mp4",
    "Grimdark Miniature Painting - 4 Dec 2026, 12.59 pm.mp4",
    "Grimdark Miniature Painting.mp4",
]

# Documentación -> 05_Documentacion
archivos_documentacion = [
    "nota_actualizacion_ficha_mundo.txt",
    "README.md",
]

# Archivos ambiguos/temporales (no se borran, se listan y se mueven a revisión)
archivos_ambiguos = [
    ".dsh_write_test.txt",
    ".gitattributes",
]

def mover_archivo(origen, destino_carpeta):
    src = os.path.join(RUTA, origen)
    dst = os.path.join(RUTA, destino_carpeta, origen)
    if not os.path.exists(src):
        print(f"[SKIP] No encontrado: {origen}")
        return
    try:
        shutil.move(src, dst)
        print(f"[MOV] {origen} -> {destino_carpeta}/")
    except Exception as e:
        print(f"[ERR] {origen}: {e}")

print("\n=== Moviendo archivos ===")
for f in archivos_scraping:
    mover_archivo(f, "01_Base_de_Datos_y_Scraping")
for f in archivos_transmedia:
    mover_archivo(f, "02_Contenido_Transmedia")
for f in archivos_ficha:
    mover_archivo(f, "03_Ficha_Tecnica")
for f in archivos_visuales:
    mover_archivo(f, "04_Recursos_Visuales")
for f in archivos_documentacion:
    mover_archivo(f, "05_Documentacion")

# Archivos ambiguos: se dejan en raíz con aviso (no se borran)
print("\n=== Archivos ambiguos/temporales (NO borrados, dejados en raíz) ===")
for f in archivos_ambiguos:
    if os.path.exists(os.path.join(RUTA, f)):
        print(f"[AMBIGUO] {f} - dejar en raíz para revisión")

print("\nOrganización de archivos completada.")
