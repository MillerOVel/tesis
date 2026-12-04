"""Renombra capturas de chats con atajos de teclado, una por una.

Uso:  python docs/herramientas/renombrar_capturas.py

Elige la carpeta y el código del negocio (N1, N2…). Las fotos se muestran de la más reciente a la más
antigua (fecha y hora del nombre de WhatsApp). Cada tecla renombra la foto actual y pasa a la siguiente:

  Enter     mismo cliente: siguiente captura del mismo chat     N1_c003_01 -> N1_c003_02
  N         cliente nuevo: nueva conversación desde 01          N1_c003_02 -> N1_c004_01
  Q         negocio nuevo: siguiente negocio desde c001_01      N1_c004_01 -> N2_c001_01
  Espacio   saltar esta foto sin renombrarla
  Supr      deshacer: vuelve a la foto anterior y le devuelve su nombre original

La extensión se conserva y nunca se sobrescribe un archivo existente. Si la carpeta ya tiene fotos
renombradas, continúa desde la última conversación de ese negocio.
"""

import re
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog

from PIL import Image, ImageOps, ImageTk

EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
PATRON = re.compile(r"^(?P<neg>[A-Za-z]+)(?P<num>\d+)_c(?P<conv>\d+)_(?P<cap>\d+)$")
NEGOCIO = re.compile(r"^(?P<neg>[A-Za-z]+)(?P<num>\d+)$")
# "WhatsApp Image 2026-11-20 at 8.15.14 PM (1)" (también acepta 24 h: "at 20.15.14")
WHATSAPP = re.compile(
    r"(?P<fecha>\d{4}-\d{2}-\d{2}) at (?P<h>\d{1,2})\.(?P<m>\d{2})\.(?P<s>\d{2})"
    r"(?:\s*(?P<ampm>[AP]M))?(?:\s*\((?P<n>\d+)\))?", re.IGNORECASE)
MAS_RECIENTE_PRIMERO = True  # False = de la más antigua a la más reciente


def clave_temporal(p: Path):
    """(fecha, segundos del día, n.º de copia) a partir del nombre de WhatsApp."""
    m = WHATSAPP.search(p.stem)
    h = int(m["h"])
    if m["ampm"]:
        h = h % 12 + (12 if m["ampm"].upper() == "PM" else 0)
    return (m["fecha"], h * 3600 + int(m["m"]) * 60 + int(m["s"]), int(m["n"] or 0))


def ordenar(fotos):
    """Primero las de WhatsApp en orden temporal; luego las demás (ya renombradas u otras), por nombre."""
    fotos = list(fotos)
    whatsapp = sorted((p for p in fotos if WHATSAPP.search(p.stem)), key=clave_temporal,
                      reverse=MAS_RECIENTE_PRIMERO)
    return whatsapp + sorted((p for p in fotos if not WHATSAPP.search(p.stem)), key=lambda p: p.name.lower())


def nombre(prefijo: str, num: int, conv: int, cap: int) -> str:
    return f"{prefijo}{num}_c{conv:03d}_{cap:02d}"


class Estado:
    """Negocio, conversación y captura del último nombre asignado (conv = 0: aún no hay ninguna)."""

    def __init__(self, prefijo: str, num: int, conv: int = 0, cap: int = 0):
        self.prefijo, self.num, self.conv, self.cap = prefijo, num, conv, cap

    def copia(self):
        return Estado(self.prefijo, self.num, self.conv, self.cap)

    def mismo_cliente(self):
        return self.cliente_nuevo() if self.conv == 0 else Estado(self.prefijo, self.num, self.conv, self.cap + 1)

    def cliente_nuevo(self):
        return Estado(self.prefijo, self.num, self.conv + 1, 1)

    def negocio_nuevo(self):
        return Estado(self.prefijo, self.num + 1, 1, 1)

    def texto(self):
        return nombre(self.prefijo, self.num, self.conv, self.cap)


def estado_inicial(carpeta: Path, codigo: str) -> Estado:
    """Continúa desde la última captura ya renombrada de ese negocio, si la hay."""
    m = NEGOCIO.match(codigo)
    prefijo, num = m["neg"].upper(), int(m["num"])
    ultimo = Estado(prefijo, num)
    for p in carpeta.iterdir():
        q = PATRON.match(p.stem)
        if q and q["neg"].upper() == prefijo and int(q["num"]) == num:
            conv, cap = int(q["conv"]), int(q["cap"])
            if (conv, cap) > (ultimo.conv, ultimo.cap):
                ultimo = Estado(prefijo, num, conv, cap)
    return ultimo


class App:
    def __init__(self, raiz: tk.Tk, carpeta: Path, estado: Estado):
        self.raiz = raiz
        self.estado = estado
        # Solo las que aún no tienen nombre de captura.
        self.fotos = ordenar(p for p in carpeta.iterdir()
                             if p.suffix.lower() in EXT and not PATRON.match(p.stem))
        self.i = 0
        self.historial = []  # (índice, ruta original, ruta nueva o None si se saltó, estado anterior)
        raiz.title("Renombrar capturas")
        alto = min(950, raiz.winfo_screenheight() - 100)
        raiz.geometry(f"900x{alto}+50+10")
        self.info = tk.Label(raiz, font=("Arial", 11))
        self.info.pack(side="top", pady=4)
        tk.Label(raiz, text="Enter = mismo cliente · N = cliente nuevo · Q = negocio nuevo · "
                            "Espacio = saltar · Supr = deshacer", font=("Arial", 10), fg="#555").pack(
            side="bottom", pady=(0, 6))
        self.opciones = tk.Label(raiz, font=("Consolas", 13), justify="left", bg="#FFF4C2", padx=10, pady=6)
        self.opciones.pack(side="bottom", pady=6)
        self.marco = tk.Frame(raiz, bg="#222")
        self.marco.pack(side="top", fill="both", expand=True)
        self.marco.pack_propagate(False)
        self.lienzo = tk.Label(self.marco, bg="#222")
        self.lienzo.place(relx=0.5, rely=0.5, anchor="center")
        raiz.bind("<Return>", lambda e: self.asignar(self.estado.mismo_cliente()))
        raiz.bind("<KP_Enter>", lambda e: self.asignar(self.estado.mismo_cliente()))
        for tecla in ("n", "N"):
            raiz.bind(tecla, lambda e: self.asignar(self.estado.cliente_nuevo()))
        for tecla in ("q", "Q"):
            raiz.bind(tecla, lambda e: self.asignar(self.estado.negocio_nuevo()))
        raiz.bind("<space>", lambda e: self.saltar())
        raiz.bind("<Delete>", lambda e: self.deshacer())
        raiz.bind("<Configure>", lambda e: self.dibujar())
        if not self.fotos:
            messagebox.showinfo("Sin fotos", "La carpeta no tiene fotos por renombrar.")
            raiz.destroy()
            return
        self.mostrar()

    def mostrar(self):
        if self.i >= len(self.fotos):
            self.info.config(text=f"Terminado: {len(self.fotos)} fotos. Supr para deshacer la última; "
                                  "cierre la ventana para salir.")
            self.opciones.config(text=f"Último nombre: {self.estado.texto() if self.estado.conv else '—'}")
            self.lienzo.config(image="")
            self.original = None
            return
        foto = self.fotos[self.i]
        self.info.config(text=f"{self.i + 1} de {len(self.fotos)} · {foto.name}")
        e = self.estado
        self.opciones.config(text=(
            f"Último:  {e.texto() if e.conv else '—'}\n"
            f"Enter →  {e.mismo_cliente().texto()}   (mismo cliente)\n"
            f"N     →  {e.cliente_nuevo().texto()}   (cliente nuevo)\n"
            f"Q     →  {e.negocio_nuevo().texto()}   (negocio nuevo)"))
        with Image.open(foto) as im:
            self.original = ImageOps.exif_transpose(im).copy()
        self.dibujar()

    def dibujar(self):
        if getattr(self, "original", None) is None:
            return
        w = max(self.marco.winfo_width(), 200)
        h = max(self.marco.winfo_height(), 200)
        im = self.original.copy()
        im.thumbnail((w, h))
        self.tk_im = ImageTk.PhotoImage(im)
        self.lienzo.config(image=self.tk_im)

    def asignar(self, nuevo: Estado):
        if self.i >= len(self.fotos):
            return
        foto = self.fotos[self.i]
        destino = foto.with_name(nuevo.texto() + foto.suffix.lower())
        if destino.exists():
            messagebox.showerror("Ya existe", f"Ya hay un archivo llamado {destino.name}.")
            return
        foto.rename(destino)
        self.historial.append((self.i, foto, destino, self.estado.copia()))
        self.estado = nuevo
        self.i += 1
        self.mostrar()

    def saltar(self):
        if self.i >= len(self.fotos):
            return
        self.historial.append((self.i, self.fotos[self.i], None, self.estado.copia()))
        self.i += 1
        self.mostrar()

    def deshacer(self):
        if not self.historial:
            return
        indice, original, nuevo, anterior = self.historial.pop()
        if nuevo is not None:
            if original.exists():
                messagebox.showerror("No se puede deshacer", f"Ya existe {original.name}.")
                self.historial.append((indice, original, nuevo, anterior))
                return
            nuevo.rename(original)
        self.i = indice
        self.estado = anterior
        self.mostrar()


if __name__ == "__main__":
    raiz = tk.Tk()
    raiz.withdraw()
    elegida = filedialog.askdirectory(title="Elige la carpeta con las capturas")
    if elegida:
        codigo = ""
        while not NEGOCIO.match(codigo):
            codigo = simpledialog.askstring("Negocio", "Código del negocio de estas capturas (ej.: N1):",
                                            initialvalue="N1", parent=raiz)
            if codigo is None:
                raise SystemExit
            codigo = codigo.strip()
        raiz.deiconify()
        App(raiz, Path(elegida), estado_inicial(Path(elegida), codigo))
        raiz.mainloop()
