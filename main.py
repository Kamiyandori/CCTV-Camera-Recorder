# main.py

import random
from camaras import CamaraIP, CamaraAnaloga
from gestor import GestorCamaras
from monitor import simular_evento
from recorder import GrabadorCamara, limpiar_grabaciones_antiguas

grabadores_activos = {}


def cargar_camaras_iniciales():
    gestor = GestorCamaras()
    gestor.cargar_desde_archivo()

    if not gestor.camaras:
        gestor.agregar_camara(CamaraIP("Entrada Principal", "Tienda Barcelona Centro", "192.168.1.10"))
        gestor.agregar_camara(CamaraAnaloga("Bodega", "Tienda Barcelona Centro", 4))
        gestor.agregar_camara(CamaraIP("Caja 1", "Tienda Madrid Norte", "192.168.2.5"))
        gestor.guardar_en_archivo()

    return gestor


def mostrar_menu():
    print("
--- Simulador de Monitoreo y Grabación de Cámaras ---")
    print("1. Ver todas las cámaras")
    print("2. Ver cámaras offline")
    print("3. Simular evento aleatorio")
    print("4. Buscar cámara por nombre")
    print("5. Agregar nueva cámara")
    print("6. Iniciar grabación continua de una cámara IP")
    print("7. Detener grabación continua")
    print("8. Ejecutar purga manual de grabaciones de más de 30 días")
    print("9. Salir")


def main():
    gestor = cargar_camaras_iniciales()

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            for linea in gestor.listar_todas():
                print(linea)

        elif opcion == "2":
            offline = gestor.listar_offline()
            if offline:
                for linea in offline:
                    print(linea)
            else:
                print("No hay cámaras offline.")

        elif opcion == "3":
            if gestor.camaras:
                camara = random.choice(gestor.camaras)
                print(simular_evento(camara))
                gestor.guardar_en_archivo()
            else:
                print("No hay cámaras registradas.")

        elif opcion == "4":
            nombre = input("Nombre de la cámara: ")
            encontrada = gestor.buscar_por_nombre(nombre)
            print(encontrada.info() if encontrada else "Cámara no encontrada.")

        elif opcion == "5":
            nombre = input("Nombre de la cámara: ")
            ubicacion = input("Ubicación/Sede: ")
            tipo = input("¿Tipo? (ip / analoga): ").strip().lower()

            if tipo == "ip":
                ip = input("Dirección IP: ")
                url = input("URL Stream (opcional, presiona Enter para valor por defecto): ").strip()
                nueva_camara = CamaraIP(nombre, ubicacion, ip, url_stream=url)
                print(gestor.agregar_camara(nueva_camara))
                gestor.guardar_en_archivo()
            elif tipo == "analoga":
                canal = input("Canal del NVR: ")
                nueva_camara = CamaraAnaloga(nombre, ubicacion, canal)
                print(gestor.agregar_camara(nueva_camara))
                gestor.guardar_en_archivo()
            else:
                print("Tipo no reconocido. Usa 'ip' o 'analoga'.")

        elif opcion == "6":
            nombre = input("Nombre de la cámara IP a grabar: ")
            cam = gestor.buscar_por_nombre(nombre)
            if cam and isinstance(cam, CamaraIP):
                if cam.nombre in grabadores_activos:
                    print("Esa cámara ya se está grabando actualmente.")
                else:
                    grabador = GrabadorCamara(cam.url_stream, nombre_camara=cam.nombre)
                    grabador.start()
                    grabadores_activos[cam.nombre] = grabador
                    print(f"Grabación iniciada en segundo plano para '{cam.nombre}'.")
            else:
                print("Cámara no encontrada o no es una Cámara IP.")

        elif opcion == "7":
            nombre = input("Nombre de la cámara a detener: ")
            if nombre in grabadores_activos:
                grabadores_activos[nombre].detener()
                del grabadores_activos[nombre]
                print(f"Grabación detenida para '{nombre}'.")
            else:
                print("No hay grabación activa para esa cámara.")

        elif opcion == "8":
            limpiar_grabaciones_antiguas()
            print("Purga de grabaciones de más de 30 días ejecutada.")

        elif opcion == "9":
            print("Cerrando grabaciones activas...")
            for g in grabadores_activos.values():
                g.detener()
            print("Cerrando el simulador. ¡Hasta luego!")
            break

        else:
            print("Opción no válida, intenta de nuevo.")


if __name__ == "__main__":
    main()
