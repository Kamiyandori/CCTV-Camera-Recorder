# CCTV Camera Manager & Continuous Recorder

Sistema completo en Python para la gestión, simulación, monitoreo en tiempo real y **grabación continua de cámaras CCTV** en disco duro con **rotación automática de almacenamiento de 30 días**.

## 🚀 Novedades y Características

- **Grabación Continua en PC:** Módulo dedicado (`recorder.py`) que escribe el flujo RTSP/HTTP de cámaras IP directamente en el disco en formato `.mp4`.
- **Rotación Automática a 30 Días:** Función de mantenimiento que escanea el directorio de grabaciones y elimina automáticamente aquellos archivos con una antigüedad superior a 30 días para evitar saturación de disco.
- **Modelado POO:** Jerarquía de clases (`Camara`, `CamaraIP`, `CamaraAnaloga`).
- **Interfaces GUI y CLI:** Soporte para ventana gráfica interactiva (`main_gui.py`) y menú por terminal (`main.py`).
- **Visualizador RTSP/HTTP con OpenCV:** Transmisión y previsualización en vivo (`ver_camara_movil.py`).

## 🛠️ Instalación

```bash
git clone https://github.com/TU_USUARIO/cctv-camera-manager.git
cd cctv-camera-manager
pip install -r requirements.txt
```

## 💻 Ejecución

- **Iniciar la Interfaz Gráfica:** `python main_gui.py`
- **Iniciar el Menú por Consola:** `python main.py`
- **Visualizar y Grabar Stream Directo:** `python ver_camara_movil.py`
