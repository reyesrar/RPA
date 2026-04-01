"""
loader.py
Módulo para leer y preparar los datos del archivo Excel.
"""

import pandas as pd


DATA_PATH = "data/Ventas - Fundamentos.xlsx"


def cargar_datos():
    # Leer las tres hojas del archivo
    ventas_historicas = pd.read_excel(DATA_PATH, sheet_name="VENTAS")
    nuevos_registros = pd.read_excel(DATA_PATH, sheet_name="NUEVOS REGISTROS")
    vehiculos = pd.read_excel(DATA_PATH, sheet_name="VEHICULOS")

    # Eliminar columnas vacías o sin nombre que trae el Excel
    ventas_historicas = ventas_historicas.loc[
        :, ~ventas_historicas.columns.str.startswith("Unnamed")
    ]
    nuevos_registros = nuevos_registros.loc[
        :, ~nuevos_registros.columns.str.startswith("Unnamed")
    ]

    # Combinar ventas históricas con los nuevos registros
    ventas = pd.concat([ventas_historicas, nuevos_registros], ignore_index=True)

    # Retornar los DataFrames limpios
    return ventas, vehiculos