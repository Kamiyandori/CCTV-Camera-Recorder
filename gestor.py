# gestor.py

import json
from camaras import CamaraIP, CamaraAnaloga


class GestorCamaras:
    def __init__(self):
        self.camaras = []

    def agregar_camara(self, camara):
        self.camaras.append(camara)
        return f"Cámara '{camara.nombre}' agregada al sistema."

    def listar_todas(self):
        return [camara.info() for camara in self.camaras]

    def listar_offline(self):
        return [camara.info() for camara in self.camaras if camara.estado == "Desconectada"]

    def buscar_por_nombre(self, nombre):
        for camara in self.camaras:
            if camara.nombre.lower() == nombre.lower():
                return camara
        return None

    def listar_por_ubicacion(self, ubicacion):
        return [camara.info() for camara in self.camaras if camara.ubicacion.lower() == ubicacion.lower()]

    def guardar_en_archivo(self, ruta="camaras.json"):
        datos = []
        for camara in self.camaras:
            if isinstance(camara, CamaraIP):
                datos.append({
                    "tipo": "ip",
                    "nombre": camara.nombre,
                    "ubicacion": camara.ubicacion,
                    "estado": camara.estado,
                    "direccion_ip": camara.direccion_ip,
                    "url_stream": camara.url_stream
                })
            elif isinstance(camara, CamaraAnaloga):
                datos.append({
                    "tipo": "analoga",
                    "nombre": camara.nombre,
                    "ubicacion": camara.ubicacion,
                    "estado": camara.estado,
                    "canal_nvr": camara.canal_nvr
                })

        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)

    def cargar_desde_archivo(self, ruta="camaras.json"):
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                datos = json.load(f)
        except FileNotFoundError:
            return

        self.camaras = []
        for item in datos:
            if item["tipo"] == "ip":
                url = item.get("url_stream", "")
                camara = CamaraIP(item["nombre"], item["ubicacion"], item["direccion_ip"], url_stream=url)
            else:
                camara = CamaraAnaloga(item["nombre"], item["ubicacion"], item["canal_nvr"])
            camara.estado = item["estado"]
            self.camaras.append(camara)
