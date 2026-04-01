"""
visualizer.py
Módulo responsable de generar todas las visualizaciones requeridas del proyecto.
Los gráficos se guardan en la carpeta reports/.
"""

import os
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd


OUTPUT_DIR = "reports"

# Paleta de colores consistente en todos los gráficos
COLORES = ["#2196F3", "#4CAF50", "#FF9800", "#E91E63", "#9C27B0"]


def _guardar(nombre: str) -> str:
    # Guardar el grafico actual en la carpeta de salida con el nombre dado
    ruta = os.path.join(OUTPUT_DIR, nombre)
    plt.savefig(ruta, bbox_inches="tight", dpi=150)
    plt.close()
    return ruta


def grafico_ventas_por_sede(ventas_por_sede: pd.Series) -> str:
    """
    Gráfico de barras: Total de ventas sin IGV por sede.
    """

    # Crear figura y eje
    fig, ax = plt.subplots(figsize=(8, 5))

    # Graficar las barras
    ventas_por_sede.plot(kind="bar", ax=ax, color=COLORES, edgecolor="white")

    # Personalizar el gráfico
    ax.set_title("Ventas sin IGV por Sede", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Sede", fontsize=11)
    ax.set_ylabel("Total Ventas sin IGV ($/.)", fontsize=11)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"$/. {x:,.0f}"))
    ax.tick_params(axis="x", rotation=30)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    fig.tight_layout()

    return _guardar("ventas_por_sede.png")


def grafico_top_modelos(top_modelos: pd.Series) -> str:
    """
    Gráfico de barras horizontales: Top 5 modelos de vehículos más vendidos.
    """

    # Crear figura y eje
    fig, ax = plt.subplots(figsize=(8, 5))

    # Graficar las barras horizontales
    top_modelos.sort_values().plot(kind="barh", ax=ax, color=COLORES[::-1], edgecolor="white")

    # Personalizar el gráfico
    ax.set_title("Top 5 Modelos Más Vendidos", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Cantidad de Ventas", fontsize=11)
    ax.set_ylabel("Modelo", fontsize=11)
    ax.grid(axis="x", linestyle="--", alpha=0.5)

    # Etiquetas de valor al final de cada barra
    for bar in ax.patches:
        ax.text(
            bar.get_width() + 2,
            bar.get_y() + bar.get_height() / 2,
            str(int(bar.get_width())),
            va="center", fontsize=10,
        )

    # Ajustar layout para evitar solapamientos
    fig.tight_layout()
    return _guardar("top_modelos.png")


def grafico_ventas_por_canal(ventas_por_canal: pd.Series) -> str:
    """
    Gráfico de barras: Total de ventas sin IGV por canal.
    """

    # Crear figura y eje
    fig, ax = plt.subplots(figsize=(10, 5))

    # Graficar las barras
    colores_canal = plt.cm.Blues([0.4 + 0.06 * i for i in range(len(ventas_por_canal))])
    ventas_por_canal.plot(kind="bar", ax=ax, color=colores_canal, edgecolor="white")

    # Personalizar el gráfico
    ax.set_title("Canales con Más Ventas (sin IGV)", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Canal", fontsize=11)
    ax.set_ylabel("Total Ventas sin IGV ($/.)", fontsize=11)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"$/. {x:,.0f}"))
    ax.tick_params(axis="x", rotation=40)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    fig.tight_layout()

    return _guardar("ventas_por_canal.png")


def grafico_segmento_clientes(segmento_clientes: pd.Series) -> str:
    """
    Gráfico circular: Distribución de ventas sin IGV por segmento de cliente.
    """

    # Crear figura y eje
    fig, ax = plt.subplots(figsize=(6, 6))

    # Graficar el gráfico circular
    ax.pie(
        segmento_clientes,
        labels=segmento_clientes.index,
        autopct="%1.1f%%",
        colors=COLORES[:len(segmento_clientes)],
        startangle=140,
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )

    # Personalizar el gráfico
    ax.set_title(
        "Segmento de Clientes\npor Ventas sin IGV",
        fontsize=14, fontweight="bold", pad=15,
    )

    # Ajustar layout para evitar solapamientos
    fig.tight_layout()

    return _guardar("segmento_clientes.png")


def grafico_dashboard(resultados: dict) -> str:
    """
    Dashboard resumen con las métricas clave del análisis.
    """

    # Crear figura y layout
    fig = plt.figure(figsize=(14, 8))
    fig.suptitle("Dashboard de Ventas — Resumen Ejecutivo", fontsize=16, fontweight="bold", y=0.98)

    # Layout: 2 filas, 3 columnas
    gs = fig.add_gridspec(2, 3, hspace=0.45, wspace=0.35)

    # Tarjetas de métricas
    metricas = [
        ("Total Ventas", f"{resultados['total_ventas']:,}", "transacciones"),
        ("Clientes Únicos", f"{resultados['clientes_unicos']:,}", "clientes"),
        ("Ingresos sin IGV", f"$/. {resultados['totales']['sin_igv']:,.0f}", ""),
    ]

    # Crear las tarjetas de métricas en la fila superior
    for i, (titulo, valor, subtitulo) in enumerate(metricas):
        ax = fig.add_subplot(gs[0, i])
        ax.set_facecolor("#F0F4FF")
        ax.text(0.5, 0.65, valor, ha="center", va="center", fontsize=18,
                fontweight="bold", color="#1565C0", transform=ax.transAxes)
        ax.text(0.5, 0.30, titulo, ha="center", va="center", fontsize=11,
                color="#333333", transform=ax.transAxes)
        if subtitulo:
            ax.text(0.5, 0.12, subtitulo, ha="center", va="center", fontsize=9,
                    color="#666666", transform=ax.transAxes)
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_edgecolor("#BBDEFB")
            spine.set_linewidth(1.5)

    # Barras: Ventas por sede
    ax_sede = fig.add_subplot(gs[1, 0:2])
    por_sede = resultados["ventas_por_sede"]
    bars = ax_sede.bar(por_sede.index, por_sede.values, color=COLORES, edgecolor="white")
    ax_sede.set_title("Ventas sin IGV por Sede", fontsize=11, fontweight="bold")
    ax_sede.set_ylabel("$/.")
    ax_sede.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x/1e6:.0f}M"))
    ax_sede.tick_params(axis="x", rotation=25, labelsize=8)
    ax_sede.grid(axis="y", linestyle="--", alpha=0.4)

    # Circular: Segmento
    ax_seg = fig.add_subplot(gs[1, 2])
    segmento = resultados["segmento_clientes"]
    ax_seg.pie(
        segmento,
        labels=segmento.index,
        autopct="%1.1f%%",
        colors=COLORES[:len(segmento)],
        startangle=140,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
        textprops={"fontsize": 9},
    )
    ax_seg.set_title("Segmento de Clientes", fontsize=11, fontweight="bold")

    return _guardar("dashboard.png")


def generar_todos(resultados: dict) -> list:
    """
    Genera todos los gráficos del proyecto y retorna las rutas de los archivos.
    """

    # Asegurar que la carpeta de salida exista
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Generar cada gráfico y almacenar las rutas en una lista
    rutas = [
        grafico_ventas_por_sede(resultados["ventas_por_sede"]),
        grafico_top_modelos(resultados["top_modelos"]),
        grafico_ventas_por_canal(resultados["ventas_por_canal"]),
        grafico_segmento_clientes(resultados["segmento_clientes"]),
        grafico_dashboard(resultados),
    ]

    # Imprimir mensaje de éxito con la cantidad de gráficos generados
    print(f"✓ {len(rutas)} gráficos generados en '{OUTPUT_DIR}/'")
    return rutas