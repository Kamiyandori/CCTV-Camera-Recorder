# monitor.py

import random
from datetime import datetime
from camaras import CamaraIP, CamaraAnaloga
from gestor import GestorCamaras


def registrar_log(mensaje):
    marca_tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open("log_incidencias.txt", "a", encoding="utf-8") as f:
            f.write(f"[{marca_tiempo}] {mensaje}
")
    except Exception as error:
        print("No se pudo escribir el log:", error)


def simular_evento(camara):
    if camara.estado == "En línea":
        mensaje = camara.desconectar()
    else:
        mensaje = camara.reconectar()
    registrar_log(mensaje)
    return mensaje


if __name__ == "__main__":
    gestor = GestorCamaras()

    gestor.agregar_camara(CamaraIP("Entrada Principal", "Tienda Barcelona Centro", "192.168.1.10"))
    gestor.agregar_camara(CamaraAnaloga("Bodega", "Tienda Barcelona Centro", 4))
    gestor.agregar_camara(CamaraIP("Caja 1", "Tienda Madrid Norte", "192.168.2.5"))

    print("Simulando 5 eventos aleatorios...
")

    for _ in range(5):
        camara_random = random.choice(gestor.camaras)
        resultado = simular_evento(camara_random)
        print(resultado)

    print("
Estado final de todas las cámaras:")
    for linea in gestor.listar_todas():
        print(linea)

    print("
Revisa el archivo 'log_incidencias.txt' para ver el historial completo.")
