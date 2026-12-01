import csv
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import operaciones  # noqa: E402


def _escribir(carpeta, nombre, columnas, filas):
    with open(os.path.join(carpeta, nombre), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(columnas)
        w.writerows(filas)


@pytest.fixture
def datos(tmp_path):
    """Archivos CSV pequeños con resultados conocidos."""
    _escribir(tmp_path, "Organization_v3.csv", ["organizationIdentifier", "name"],
              [["ORG-1", "Uno"], ["ORG-2", "Dos"], ["ORG-3", "Tres"]])
    _escribir(tmp_path, "Product_v6.csv", ["partNumber", "status"],
              [["P1", "ACTIVE"], ["P2", "INACTIVE"], ["P3", "inactive"], ["P4", "ACTIVE"]])
    _escribir(tmp_path, "Order_v3.csv", ["orderIdentifier", "buyer.organizationIdentifier", "totalValue"],
              [["O1", "ORG-1", "100.50"], ["O2", "ORG-2", "20"], ["O3", "ORG-1", "9.50"], ["O4", "ORG-1", ""]])
    return str(tmp_path)


# 3.1
def test_contar_organizaciones(datos):
    assert operaciones.contar_organizaciones(carpeta=datos) == 3


def test_contar_organizaciones_datos_reales():
    assert operaciones.contar_organizaciones() > 0


# 3.2
def test_contar_productos_inactivos(datos):
    assert operaciones.contar_productos_inactivos(carpeta=datos) == 2


def test_contar_productos_inactivos_datos_reales():
    assert operaciones.contar_productos_inactivos() >= 0


# 3.3
def test_total_compra(datos):
    assert operaciones.total_compra("ORG-1", carpeta=datos) == 110.0


def test_total_compra_comprador_sin_ordenes(datos):
    assert operaciones.total_compra("NO-EXISTE", carpeta=datos) == 0.0
