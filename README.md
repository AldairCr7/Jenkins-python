# Jenkins-python

Práctica U4_8 **Agentes en Jenkins** (DevOps, Unidad 4: CI/CD).

- `operaciones.py`: funciones sobre los CSV de `data/`
  - `contar_organizaciones()` → organizaciones registradas en `Organization_v3.csv`
  - `contar_productos_inactivos()` → productos con status `INACTIVE` en `Product_v6.csv`
  - `total_compra(comprador)` → suma de `totalValue` de un `buyer.organizationIdentifier` en `Order_v3.csv`
- `tests/test_operaciones.py`: pruebas unitarias con pytest.
- `Jenkinsfile`: pipeline que corre en el agente con etiqueta `python` (contenedor Docker conectado por SSH).

> Los CSV de `data/` son de ejemplo, con las mismas columnas que los de `Sample.Data.v3.zip` de IBM.
> Para usar los originales, reemplaza los tres archivos por los del zip.

## Consola

```
python3 hola.py
python3 operaciones.py ORG-ACME
python3 -m pytest --junitxml=reports/results.xml
```
