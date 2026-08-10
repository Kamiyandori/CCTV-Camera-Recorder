# ver_camara_movil.py

import cv2
import os
from recorder import GrabadorCamara, limpiar_grabaciones_antiguas

url_stream = "http://192.168.1.128:8080/video"

limpiar_grabaciones_antiguas(dias=30)

grabador = GrabadorCamara(url_stream, nombre_camara="camara_movil", retencion_dias=30)
grabador.start()

captura = cv2.VideoCapture(url_stream)

print("Visualizando y grabando transmisión en vivo...")
print("Presiona la tecla 'q' en la ventana para detener.")

while True:
    ret, frame = captura.read()
    if not ret:
        print("No se pudo leer el stream. Revisa la URL o la conexión.")
        break

    cv2.imshow("Cámara del móvil (Visualización y Grabación Activa)", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

captura.release()
grabador.detener()
grabador.join()
cv2.destroyAllWindows()

print("Transmisión finalizada y vídeo guardado en la carpeta 'grabaciones/'.")
