"""Operaciones sobre los archivos CSV de Sample.Data.v3 de IBM (Práctica U4_8)."""
import csv
import os
import sys

CARPETA_DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def _leer(nombre_archivo, carpeta=CARPETA_DATOS):
    """Regresa las filas del CSV como diccionarios (columna -> valor)."""
    ruta = os.path.join(carpeta, nombre_archivo)
    with open(ruta, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def contar_organizaciones(archivo="Organization_v3.csv", carpeta=CARPETA_DATOS):
    """3.1 Cantidad de organizaciones registradas en Organization_v3.csv."""
    return len(_leer(archivo, carpeta))


def contar_productos_inactivos(archivo="Product_v6.csv", carpeta=CARPETA_DATOS):
    """3.2 Cantidad de productos con status INACTIVE en Product_v6.csv."""
    return sum(1 for fila in _leer(archivo, carpeta)
               if fila.get("status", "").strip().upper() == "INACTIVE")


def total_compra(comprador, archivo="Order_v3.csv", carpeta=CARPETA_DATOS):
    """3.3 Suma de totalValue de las órdenes cuyo buyer.organizationIdentifier es `comprador`."""
    total = 0.0
    for fila in _leer(archivo, carpeta):
        if fila.get("buyer.organizationIdentifier", "").strip() == comprador:
            valor = fila.get("totalValue", "").strip()
            if valor:
                total += float(valor)
    return round(total, 2)


if __name__ == "__main__":
    comprador = sys.argv[1] if len(sys.argv) > 1 else "ORG-ACME"
    print(f"Organizaciones registradas: {contar_organizaciones()}")
    print(f"Productos INACTIVE:         {contar_productos_inactivos()}")
    print(f"Total de compra de {comprador}: {total_compra(comprador)}")
