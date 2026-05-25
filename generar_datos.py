"""Genera datos sintéticos de ventas y los guarda en CSV."""

import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

PRODUCTOS = [
    "Laptop Pro 15",
    "Monitor 27\"",
    "Teclado mecánico",
    "Mouse inalámbrico",
    "Auriculares BT",
    "Webcam HD",
    "Disco SSD 1TB",
    "Memoria RAM 16GB",
    "Impresora láser",
    "Tablet 10\"",
]

PRECIOS_BASE = {
    "Laptop Pro 15": 1299.99,
    "Monitor 27\"": 349.50,
    "Teclado mecánico": 89.90,
    "Mouse inalámbrico": 45.00,
    "Auriculares BT": 79.99,
    "Webcam HD": 59.95,
    "Disco SSD 1TB": 119.00,
    "Memoria RAM 16GB": 69.50,
    "Impresora láser": 249.00,
    "Tablet 10\"": 399.00,
}


def generar_ventas(n_registros: int = 500, seed: int = 42) -> pd.DataFrame:
    random.seed(seed)
    fecha_inicio = datetime(2024, 1, 1)
    fecha_fin = datetime(2025, 5, 24)
    dias_rango = (fecha_fin - fecha_inicio).days

    filas = []
    for _ in range(n_registros):
        producto = random.choice(PRODUCTOS)
        fecha = fecha_inicio + timedelta(days=random.randint(0, dias_rango))
        cantidad = random.choices(
            [1, 2, 3, 4, 5, 10],
            weights=[50, 25, 12, 7, 4, 2],
            k=1,
        )[0]
        variacion = random.uniform(0.85, 1.15)
        precio = round(PRECIOS_BASE[producto] * variacion, 2)

        filas.append(
            {
                "fecha": fecha.strftime("%Y-%m-%d"),
                "producto": producto,
                "cantidad": cantidad,
                "precio": precio,
            }
        )

    df = pd.DataFrame(filas)
    return df.sort_values("fecha").reset_index(drop=True)


if __name__ == "__main__":
    salida = Path(__file__).parent / "datos_ventas.csv"
    df = generar_ventas()
    df.to_csv(salida, index=False, encoding="utf-8")
    print(f"Generados {len(df)} registros en {salida}")
