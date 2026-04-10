"""
notifier.py
Módulo responsable de enviar el reporte de ventas por WhatsApp mediante Twilio.
Sube los reportes a ImgBB para obtener URLs públicas antes de enviarlos.
Ajustado al límite de 5 mensajes diarios del Sandbox de Twilio.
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
    return response.json()["data"]["image"]["url"]


def enviar_reporte(resultados: dict, rutas: list):
    """
    Sube todos los reportes a ImgBB y los envía por WhatsApp mediante Twilio.
    """
    account_sid = os.environ["TWILIO_ACCOUNT_SID"]
    auth_token  = os.environ["TWILIO_AUTH_TOKEN"]
    from_number = os.environ["TWILIO_WHATSAPP_FROM"]
    to_number   = os.environ["WHATSAPP_TO"]

    client = Client(account_sid, auth_token)

    # Etiquetas de cada gráfico
    nombres = {
        "ventas_por_sede.png":   "📍 Ventas sin IGV por Sede",
        "top_modelos.png":       "🚗 Top 5 Modelos Más Vendidos",
        "ventas_por_canal.png":  "📣 Canales con Más Ventas",
        "segmento_clientes.png": "👥 Segmento de Clientes",
    }

    # Separar dashboard del resto de gráficos
    dashboard = next(r for r in rutas if r.endswith("dashboard.png"))
    graficos  = [r for r in rutas if not r.endswith("dashboard.png")]

    # Construir mensaje de métricas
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

    # Mensaje 1: métricas + dashboard adjunto (cuenta como 1 solo mensaje)
    print("      › Subiendo dashboard.png...")
    url_dashboard = _subir_imagen(dashboard)
    client.messages.create(
        from_=from_number,
        to=to_number,
        body=mensaje,
        media_url=[url_dashboard],
    )

    # Mensajes 2-5: un mensaje por cada gráfico restante
    for ruta in graficos:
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