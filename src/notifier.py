"""
notifier.py
Módulo responsable de enviar el reporte de ventas por WhatsApp mediante Twilio.
Sube los reportes a ImgBB para obtener URLs públicas antes de enviarlos.
"""

import os
import base64
import requests
from twilio.rest import Client


def _subir_imagen(ruta: str) -> str:
    """
    Sube una imagen a ImgBB y retorna su URL pública.
    """
    api_key = os.environ["IMGBB_API_KEY"]

    with open(ruta, "rb") as f:
        imagen_b64 = base64.b64encode(f.read()).decode("utf-8")

    response = requests.post(
        "https://api.imgbb.com/1/upload",
        data={"key": api_key, "image": imagen_b64},
    )
    response.raise_for_status()
    return response.json()["data"]["url"]


def enviar_reporte(resultados: dict, rutas: list):
    """
    Sube todos los reportes a ImgBB y los envía por WhatsApp mediante Twilio.
    Primero envía un mensaje con las métricas y luego uno por cada gráfico.
    """
    account_sid = os.environ["TWILIO_ACCOUNT_SID"]
    auth_token  = os.environ["TWILIO_AUTH_TOKEN"]
    from_number = os.environ["TWILIO_WHATSAPP_FROM"]
    to_number   = os.environ["WHATSAPP_TO"]

    client = Client(account_sid, auth_token)

    # 1. Mensaje de texto con las métricas clave
    top_modelos = "\n".join(
        f"  {i+1}. {modelo} ({cantidad} ventas)"
        for i, (modelo, cantidad) in enumerate(resultados["top_modelos"].items())
    )

    mensaje = (
        "📊 *Reporte de Ventas — RPA*\n\n"
        f"🔢 Total de ventas: {resultados['total_ventas']:,}\n"
        f"👥 Clientes únicos: {resultados['clientes_unicos']:,}\n"
        f"💰 Ingresos sin IGV: $/. {resultados['totales']['sin_igv']:,.2f}\n"
        f"💰 Ingresos con IGV: $/. {resultados['totales']['con_igv']:,.2f}\n\n"
        f"🏆 *Top 5 modelos más vendidos:*\n{top_modelos}"
    )

    client.messages.create(from_=from_number, to=to_number, body=mensaje)

    # 2. Un mensaje por cada gráfico
    nombres = {
        "ventas_por_sede.png":    "📍 Ventas sin IGV por Sede",
        "top_modelos.png":        "🚗 Top 5 Modelos Más Vendidos",
        "ventas_por_canal.png":   "📣 Canales con Más Ventas",
        "segmento_clientes.png":  "👥 Segmento de Clientes",
        "dashboard.png":          "📊 Dashboard Resumen",
    }

    for ruta in rutas:
        nombre_archivo = os.path.basename(ruta)
        titulo = nombres.get(nombre_archivo, nombre_archivo)

        print(f"      › Subiendo {nombre_archivo}...")
        url = _subir_imagen(ruta)

        client.messages.create(
            from_=from_number,
            to=to_number,
            body=titulo,
            media_url=[url],
        )

    print(f"      ✓ Reporte enviado ({len(rutas)} gráficos)")