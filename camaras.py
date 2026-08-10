# camaras.py

class Camara:
    def __init__(self, nombre, ubicacion):
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.estado = "En línea"

    def desconectar(self):
        self.estado = "Desconectada"
        return f"{self.nombre} ({self.ubicacion}) se ha desconectado."

    def reconectar(self):
        self.estado = "En línea"
        return f"{self.nombre} ({self.ubicacion}) reconectada."

    def info(self):
        return f"[{self.estado}] {self.nombre} - {self.ubicacion}"


class CamaraIP(Camara):
    def __init__(self, nombre, ubicacion, direccion_ip, url_stream=""):
        super().__init__(nombre, ubicacion)
        self.direccion_ip = direccion_ip
        self.url_stream = url_stream or f"http://{direccion_ip}:8080/video"

    def info(self):
        return f"{super().info()} | IP: {self.direccion_ip} | Stream: {self.url_stream}"


class CamaraAnaloga(Camara):
    def __init__(self, nombre, ubicacion, canal_nvr):
        super().__init__(nombre, ubicacion)
        self.canal_nvr = canal_nvr

    def info(self):
        return f"{super().info()} | Canal NVR: {self.canal_nvr}"


if __name__ == "__main__":
    cam1 = CamaraIP("Entrada Principal", "Tienda Barcelona Centro", "192.168.1.10")
    cam2 = CamaraAnaloga("Bodega", "Tienda Barcelona Centro", 4)

    print(cam1.info())
    print(cam2.info())
    print(cam1.desconectar())
    print(cam1.info())
