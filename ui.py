import tkinter as tk
from tkinter import ttk, messagebox
from api import obtener_personajes
from PIL import Image, ImageTk
import requests
from io import BytesIO

class DragonBallApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Dragon Ball Z - Buscador de Personajes")
        self.root.geometry("520x700")

        # Cargar personajes desde la API
        self.personajes = obtener_personajes()

        # ---- BUSCADOR ----
        tk.Label(root, text="Nombre del personaje:", font=("Arial", 12)).pack(pady=5)

        self.entry_buscar = tk.Entry(root, font=("Arial", 12))
        self.entry_buscar.pack(pady=5)
        self.entry_buscar.bind("<Return>", self.buscar_personaje)

        tk.Label(
        root,
         text="Escribe el nombre en inglés para un resultado satisfactorio",
        font=("Arial", 9),
         fg="gray"
        ).pack(pady=3)

        # ---- NOMBRE ----
        self.lbl_nombre = tk.Label(root, font=("Arial", 16, "bold"))
        self.lbl_nombre.pack(pady=10)

        # ---- IMAGEN ----
        self.lbl_imagen = tk.Label(root)
        self.lbl_imagen.pack(pady=10)

        # ---- INFO ----
        self.lbl_info = tk.Label(root, wraplength=480, justify="left")
        self.lbl_info.pack(pady=10)

    def buscar_personaje(self, event=None):
        nombre = self.entry_buscar.get().strip().lower()

        if not nombre:
            messagebox.showwarning("Aviso", "Escribe el nombre de un personaje")
            return

        for personaje in self.personajes:
            if personaje["name"].lower() == nombre:
                self.mostrar_personaje(personaje)
                return

        messagebox.showerror("No encontrado", "Personaje no encontrado")

    def mostrar_personaje(self, personaje):
        self.lbl_nombre.config(text=personaje.get("name", "Desconocido"))

        info = (
            f"Raza: {personaje.get('race', 'N/A')}\n"
            f"Ki: {personaje.get('ki', 'N/A')}\n"
            f"Afiliación: {personaje.get('affiliation', 'N/A')}\n\n"
            f"{personaje.get('description', '')}"
        )
        self.lbl_info.config(text=info)

        # Cargar imagen
        try:
            img_data = requests.get(personaje["image"], timeout=10).content
            img = Image.open(BytesIO(img_data)).resize((250, 350))
            self.photo = ImageTk.PhotoImage(img)
            self.lbl_imagen.config(image=self.photo)
        except:
            self.lbl_imagen.config(image="")
