"""
analysis.py
Módulo responsable de los cálculos y métricas requeridos por el proyecto.
"""

import pandas as pd


def ventas_sin_igv_por_sede(ventas: pd.DataFrame) -> pd.Series:
    # Agrupar por sede y sumar las ventas sin IGV, ordenando de mayor a menor
    return ventas.groupby("Sede")["Precio Venta sin IGV"].sum().sort_values(ascending=False)


def top_modelos_vendidos(ventas: pd.DataFrame, vehiculos: pd.DataFrame, top: int = 5) -> pd.Series:
    # Hacer un merge para obtener el modelo de cada venta
    df = ventas.merge(vehiculos, left_on="ID_Vehículo", right_on="ID_Vehiculo", how="left")
    return df["MODELO"].value_counts().head(top)


def ventas_por_canal(ventas: pd.DataFrame) -> pd.Series:
    # Agrupar por canal y sumar las ventas sin IGV, ordenando de mayor a menor
    return ventas.groupby("Canal")["Precio Venta sin IGV"].sum().sort_values(ascending=False)


def segmento_por_ventas_sin_igv(ventas: pd.DataFrame) -> pd.Series:
    # Agrupar por segmento y sumar las ventas sin IGV, ordenando de mayor a menor
    return ventas.groupby("Segmento")["Precio Venta sin IGV"].sum()


def contar_clientes_unicos(ventas: pd.DataFrame) -> int:
    # Contar los clientes únicos utilizando la columna 'Cliente'
    return ventas["Cliente"].nunique()


def contar_ventas(ventas: pd.DataFrame) -> int:
    # Contar el número de filas en el DataFrame de ventas, que corresponde al número de transacciones
    return len(ventas)


def total_ventas(ventas: pd.DataFrame) -> dict:
    # Sumar las ventas sin IGV y con IGV, retornando un diccionario con ambos totales
    return {
        "sin_igv": ventas["Precio Venta sin IGV"].sum(),
        "con_igv": ventas["Precio Venta Real"].sum(),
    }


def ejecutar_analisis(ventas: pd.DataFrame, vehiculos: pd.DataFrame) -> dict:
    # Ejecutar cada función de análisis y almacenar los resultados en un diccionario
    return {
        "ventas_por_sede":      ventas_sin_igv_por_sede(ventas),
        "top_modelos":          top_modelos_vendidos(ventas, vehiculos),
        "ventas_por_canal":     ventas_por_canal(ventas),
        "segmento_clientes":    segmento_por_ventas_sin_igv(ventas),
        "clientes_unicos":      contar_clientes_unicos(ventas),
        "total_ventas":         contar_ventas(ventas),
        "totales":              total_ventas(ventas),
    }