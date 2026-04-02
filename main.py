"""
main.py
Carga de datos, análisis, generación de reportes y el envío por WhatsApp.
"""

from src.loader import cargar_datos
from src.analysis import ejecutar_analisis
from src.visualizer import generar_todos
from src.notifier import enviar_reporte
from dotenv import load_dotenv

load_dotenv()

def main():
    # Encabezado
    print("=" * 50)
    print("  RPA de Análisis de Ventas")
    print("=" * 50)

    # 1. Cargar datos
    print("\n[1/4] Cargando datos...")
    ventas, vehiculos = cargar_datos()
    print(f"      ✓ {len(ventas):,} registros de ventas cargados")
    print(f"      ✓ {len(vehiculos):,} vehículos en catálogo")

    # 2. Análisis
    print("\n[2/4] Ejecutando análisis...")
    resultados = ejecutar_analisis(ventas, vehiculos)
    print(f"      ✓ Clientes únicos:  {resultados['clientes_unicos']:,}")
    print(f"      ✓ Total de ventas:  {resultados['total_ventas']:,}")
    print(f"      ✓ Ingresos sin IGV: $/. {resultados['totales']['sin_igv']:,.2f}")
    print(f"      ✓ Ingresos con IGV: $/. {resultados['totales']['con_igv']:,.2f}")

    # 3. Visualizaciones
    print("\n[3/4] Generando gráficos...")
    rutas = generar_todos(resultados)
    for ruta in rutas:
        print(f"      ✓ {ruta}")

    # 4. Envío por WhatsApp
    print("\n[4/4] Enviando reporte por WhatsApp...")
    enviar_reporte(resultados, rutas)

    # Final
    print("\n" + "=" * 50)
    print("  Proceso completado exitosamente.")
    print("=" * 50)


if __name__ == "__main__":
    main()