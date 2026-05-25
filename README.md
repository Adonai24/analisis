# Análisis de ventas

Proyecto de análisis de ventas con datos sintéticos en Python.

## Requisitos

- Python 3.10+
- pandas y matplotlib

## Instalación

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Uso

1. Generar datos de ejemplo:

```bash
python generar_datos.py
```

2. Ejecutar el análisis y gráficos:

```bash
python analisis.py
```

Se generan `ventas_por_mes.png` y `top5_productos.png`.

## Estructura

| Archivo | Descripción |
|---------|-------------|
| `generar_datos.py` | Crea `datos_ventas.csv` con columnas fecha, producto, cantidad, precio |
| `analisis.py` | Ventas por mes, top productos y gráficos |
| `datos_ventas.csv` | Datos de ventas (generados) |
