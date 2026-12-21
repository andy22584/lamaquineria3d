#!/usr/bin/env python3
"""Genera catalogo/feed.csv (feed de productos para Meta Commerce Manager / WhatsApp)
a partir de catalogo/data.json. Solo incluye productos con "publicado": true."""
import csv
import json
from pathlib import Path

DOMINIO = "https://www.lamaquineria3d.com.ar"
MARCA = "La Maquinería 3D"
CAMPOS = [
    "id", "title", "description", "availability", "condition",
    "price", "link", "image_link", "brand", "product_type",
]

def generar_filas(data: dict) -> list[dict]:
    filas = []
    for categoria in data.get("categorias", []):
        for p in categoria.get("productos", []):
            # Igual que en index.html: un producto sin "publicado" (cargado
            # antes del modo borrador) se considera publicado.
            if p.get("publicado") is False:
                continue
            fotos = p.get("fotos") or []
            if not fotos:
                continue
            filas.append({
                "id": p["id"],
                "title": p["nombre"],
                "description": p.get("descripcion") or p["nombre"],
                "availability": "in stock",
                "condition": "new",
                "price": f"{p['precio']:.2f} {p['moneda']}",
                "link": f"{DOMINIO}/catalogo/",
                "image_link": f"{DOMINIO}/{fotos[0]}",
                "brand": MARCA,
                "product_type": categoria.get("nombre", ""),
            })
    return filas

def main():
    base = Path(__file__).parent
    data = json.loads((base / "data.json").read_text(encoding="utf-8"))
    filas = generar_filas(data)
    with (base / "feed.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(filas)
    print(f"feed.csv generado con {len(filas)} producto(s) publicado(s)")

if __name__ == "__main__":
    main()
