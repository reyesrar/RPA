"""
main.py
Carga de datos, análisis y generación de reportes.
"""

from src.loader import cargar_datos
from src.analysis import ejecutar_analisis
from src.visualizer import generar_todos


def main():
    # Encabezado
    print("=" * 50)
    print("  RPA de Análisis de Ventas")
    print("=" * 50)

    # 1. Cargar datos
    print("\n[1/3] Cargando datos...")
    ventas, vehiculos = cargar_datos()
    print(f"      ✓ {len(ventas):,} registros de ventas cargados")
    print(f"      ✓ {len(vehiculos):,} vehículos en catálogo")

    # 2. Análisis
    print("\n[2/3] Ejecutando análisis...")
    resultados = ejecutar_analisis(ventas, vehiculos)
    print(f"      ✓ Clientes únicos:  {resultados['clientes_unicos']:,}")
    print(f"      ✓ Total de ventas:  {resultados['total_ventas']:,}")
    print(f"      ✓ Ingresos sin IGV: $/. {resultados['totales']['sin_igv']:,.2f}")
    print(f"      ✓ Ingresos con IGV: $/. {resultados['totales']['con_igv']:,.2f}")

    # 3. Visualizaciones
    print("\n[3/3] Generando gráficos...")
    rutas = generar_todos(resultados)
    for ruta in rutas:
        print(f"      ✓ {ruta}")

    # Final
    print("\n" + "=" * 50)
    print("  Proceso completado exitosamente.")
    print("=" * 50)


if __name__ == "__main__":
    main()