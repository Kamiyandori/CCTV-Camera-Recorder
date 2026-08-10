# recorder.py

import os
import cv2
import time
import threading
from datetime import datetime, timedelta

CARPETA_GRABACIONES = "grabaciones"
RETENCION_DIAS = 30


def limpiar_grabaciones_antiguas(carpeta=CARPETA_GRABACIONES, dias=RETENCION_DIAS):
    """
    Elimina archivos de video con mas de 'dias' de antigüedad en la carpeta especificada.
    """
    if not os.path.exists(carpeta):
        return

    limite = datetime.now() - timedelta(dias=dias)

    for elemento in os.listdir(carpeta):
        ruta_completa = os.path.join(carpeta, elemento)
        if os.path.isfile(ruta_completa):
            tiempo_modificacion = datetime.fromtimestamp(os.path.getmtime(ruta_completa))
            if tiempo_modificacion < limite:
                try:
                    os.remove(ruta_completa)
                    print(f"[Rotacion] Eliminada grabacion antigua: {elemento}")
                except Exception as e:
                    print(f"[Error] No se pudo eliminar {elemento}: {e}")


class GrabadorCamara(threading.Thread):
    def __init__(self, url_stream, nombre_camara="camara", carpeta_destino=CARPETA_GRABACIONES, retencion_dias=RETENCION_DIAS):
        super().__init__()
        self.url_stream = url_stream
        self.nombre_camara = nombre_camara.replace(" ", "_").lower()
        self.carpeta_destino = carpeta_destino
        self.retencion_dias = retencion_dias
        self._detener = threading.Event()
        self.daemon = True

        if not os.path.exists(self.carpeta_destino):
            os.makedirs(self.carpeta_destino)

    def run(self):
        print(f"[*] Iniciando grabacion continua para: {self.nombre_camara}")
        
        limpiar_grabaciones_antiguas(self.carpeta_destino, self.retencion_dias)

        captura = cv2.VideoCapture(self.url_stream)

        if not captura.isOpened():
            print(f"[Error] No se pudo abrir la señal de video de {self.nombre_camara}.")
            return

        ancho = int(captura.get(cv2.CAP_PROP_FRAME_WIDTH)) or 640
        alto = int(captura.get(cv2.CAP_PROP_FRAME_HEIGHT)) or 480

        fecha_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_archivo = f"{self.nombre_camara}_{fecha_str}.mp4"
        ruta_salida = os.path.join(self.carpeta_destino, nombre_archivo)

        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        grabador = cv2.VideoWriter(ruta_salida, fourcc, 20.0, (ancho, alto))

        ultima_limpieza = time.time()

        try:
            while not self._detener.is_set():
                ret, frame = captura.read()
                if not ret:
                    time.sleep(1)
                    continue

                grabador.write(frame)

                # Ejecutar purga de archivos antiguos una vez cada hora
                if time.time() - ultima_limpieza > 3600:
                    limpiar_grabaciones_antiguas(self.carpeta_destino, self.retencion_dias)
                    ultima_limpieza = time.time()

        finally:
            captura.release()
            grabador.release()
            print(f"[+] Grabacion finalizada y guardada en: {ruta_salida}")

    def detener(self):
        self._detener.set()


if __name__ == "__main__":
    url_prueba = "http://192.168.1.128:8080/video"
    grabador_test = GrabadorCamara(url_prueba, nombre_camara="Movil_Prueba")
    grabador_test.start()

    print("Grabando durante 10 segundos de prueba...")
    time.sleep(10)
    grabador_test.detener()
    grabador_test.join()
