# main_gui.py

import tkinter as tk
from tkinter import simpledialog, messagebox
import random

from camaras import CamaraIP, CamaraAnaloga
from gestor import GestorCamaras
from monitor import simular_evento
from recorder import GrabadorCamara, limpiar_grabaciones_antiguas

gestor = GestorCamaras()
gestor.cargar_desde_archivo()

if not gestor.camaras:
    gestor.agregar_camara(CamaraIP("Entrada Principal", "Tienda Barcelona Centro", "192.168.1.10"))
    gestor.agregar_camara(CamaraAnaloga("Bodega", "Tienda Barcelona Centro", 4))
    gestor.agregar_camara(CamaraIP("Caja 1", "Tienda Madrid Norte", "192.168.2.5"))
    gestor.guardar_en_archivo()

grabadores_activos = {}

ventana = tk.Tk()
ventana.title("Sistema de Monitoreo y Grabación CCTV")
ventana.geometry("620x460")

titulo = tk.Label(ventana, text="Cámaras Registradas", font=("Arial", 14, "bold"))
titulo.pack(pady=10)

lista_camaras = tk.Listbox(ventana, width=80, height=12)
lista_camaras.pack(pady=10)


def refrescar_lista(items):
    lista_camaras.delete(0, tk.END)
    if items:
        for linea in items:
            lista_camaras.insert(tk.END, linea)
    else:
        lista_camaras.insert(tk.END, "No hay cámaras para mostrar.")


def ver_todas():
    refrescar_lista(gestor.listar_todas())


def ver_offline():
    refrescar_lista(gestor.listar_offline())


def evento_aleatorio():
    if not gestor.camaras:
        return
    camara = random.choice(gestor.camaras)
    resultado = simular_evento(camara)
    gestor.guardar_en_archivo()
    messagebox.showinfo("Evento Simulado", resultado)
    ver_todas()


def agregar_camara():
    nombre = simpledialog.askstring("Nueva Cámara", "Nombre de la cámara:")
    if not nombre:
        return
    ubicacion = simpledialog.askstring("Nueva Cámara", "Ubicación/Sede:")
    tipo = simpledialog.askstring("Nueva Cámara", "Tipo (ip / analoga):")

    if tipo:
        tipo = tipo.strip().lower()

    if tipo == "ip":
        ip = simpledialog.askstring("Nueva Cámara", "Dirección IP:")
        url = simpledialog.askstring("Nueva Cámara", "URL Stream (Opcional):")
        nueva_camara = CamaraIP(nombre, ubicacion, ip, url_stream=url or "")
    elif tipo == "analoga":
        canal = simpledialog.askstring("Nueva Cámara", "Canal del NVR:")
        nueva_camara = CamaraAnaloga(nombre, ubicacion, canal)
    else:
        messagebox.showerror("Error", "Tipo no reconocido. Usa 'ip' o 'analoga'.")
        return

    gestor.agregar_camara(nueva_camara)
    gestor.guardar_en_archivo()
    messagebox.showinfo("Éxito", f"Cámara '{nombre}' agregada.")
    ver_todas()


def iniciar_grabacion():
    seleccion = lista_camaras.curselection()
    if not seleccion:
        messagebox.showwarning("Atención", "Selecciona una cámara IP de la lista para grabar.")
        return

    indice = seleccion[0]
    cam = gestor.camaras[indice]

    if isinstance(cam, CamaraIP):
        if cam.nombre in grabadores_activos:
            messagebox.showinfo("Información", f"La cámara '{cam.nombre}' ya está grabando.")
        else:
            grabador = GrabadorCamara(cam.url_stream, nombre_camara=cam.nombre)
            grabador.start()
            grabadores_activos[cam.nombre] = grabador
            messagebox.showinfo("Grabación Iniciada", f"Grabando '{cam.nombre}'. Rotación de 30 días activa.")
    else:
        messagebox.showerror("Error", "Solo se pueden grabar señales de Cámaras IP.")


def purgar_antiguos():
    limpiar_grabaciones_antiguas()
    messagebox.showinfo("Mantenimiento", "Se ha ejecutado la purga de videos mayores a 30 días.")


frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

btn_todas = tk.Button(frame_botones, text="Ver Todas", command=ver_todas)
btn_todas.grid(row=0, column=0, padx=5)

btn_offline = tk.Button(frame_botones, text="Ver Offline", command=ver_offline)
btn_offline.grid(row=0, column=1, padx=5)

btn_evento = tk.Button(frame_botones, text="Simular Evento", command=evento_aleatorio)
btn_evento.grid(row=0, column=2, padx=5)

btn_agregar = tk.Button(frame_botones, text="Agregar Cámara", command=agregar_camara)
btn_agregar.grid(row=0, column=3, padx=5)

btn_grabar = tk.Button(frame_botones, text="Grabar Selección", command=iniciar_grabacion)
btn_grabar.grid(row=1, column=0, columnspan=2, pady=5)

btn_purgar = tk.Button(frame_botones, text="Purga (30 días)", command=purgar_antiguos)
btn_purgar.grid(row=1, column=2, columnspan=2, pady=5)

ver_todas()

ventana.mainloop()
