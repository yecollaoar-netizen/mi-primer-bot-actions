import csv
import os
import requests
from datetime import datetime, timezone


def obtener_precios():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
    respuesta = requests.get(url, timeout=10)
    datos = respuesta.json()
    btc = datos["bitcoin"]["usd"]
    eth = datos["ethereum"]["usd"]
    return btc, eth


def guardar_historial(ahora, btc, eth):
    existe = os.path.exists("historial.csv")
    with open("historial.csv", "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        if not existe:
            escritor.writerow(["fecha", "btc_usd", "eth_usd"])
        escritor.writerow([ahora, btc, eth])


def actualizar_readme():
    btc, eth = obtener_precios()
    clave = os.environ.get("MI_CLAVE")
    print("Clave recibida:", "sí" if clave else "no")
    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    contenido = f"""# Monitor Automático de Criptomonedas

Este repositorio se actualiza **automáticamente** usando **GitHub Actions** y Python.

### Cotización Actual
* **Bitcoin (BTC):** `${btc:,.2f} USD`
* **Ethereum (ETH):** `${eth:,.2f} USD`

---
*Última actualización automática: {ahora}*
"""

    with open("README.md", "w", encoding="utf-8") as archivo:
        archivo.write(contenido)

    guardar_historial(ahora, btc, eth)
    print("README.md e historial.csv actualizados correctamente.")


if __name__ == "__main__":
    actualizar_readme()
