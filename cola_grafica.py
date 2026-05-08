import tkinter as tk
from tkinter import messagebox

class Cola:

    def __init__(self):
        self.datos = []

    def enqueue(self, valor):

        self.datos.append(valor)

    def dequeue(self):

        if len(self.datos) == 0:
            return None

        return self.datos.pop(0)

    def mostrar_frente(self):

        if len(self.datos) == 0:
            return None

        return self.datos[0]

    def obtener_cola(self):

        if len(self.datos) == 0:
            return "Cola vacia"

        texto = ""

        for elemento in self.datos:

            texto += str(elemento)

            if elemento != self.datos[-1]:
                texto += " -> "

        return texto


cola = Cola()


def insertar():

    valor = entrada.get()

    if valor != "":

        cola.enqueue(valor)

        entrada.delete(0, tk.END)

        actualizar_cola()


def eliminar():

    eliminado = cola.dequeue()

    if eliminado is None:

        messagebox.showinfo("Cola", "La cola esta vacia")

    else:

        messagebox.showinfo(
            "Cola",
            f"Elemento eliminado: {eliminado}"
        )

    actualizar_cola()


def ver_frente():

    frente = cola.mostrar_frente()

    if frente is None:

        messagebox.showinfo("Cola", "La cola esta vacia")

    else:

        messagebox.showinfo(
            "Cola",
            f"Frente: {frente}"
        )


def actualizar_cola():

    texto = cola.obtener_cola()

    estructura.config(text=texto)


ventana = tk.Tk()

ventana.title("Cola")

ventana.geometry("500x300")


titulo = tk.Label(
    ventana,
    text="ESTRUCTURA COLA",
    font=("Arial", 14)
)

titulo.pack(pady=10)


entrada = tk.Entry(ventana)

entrada.pack(pady=10)


btn_insertar = tk.Button(
    ventana,
    text="Enqueue",
    width=15,
    command=insertar
)

btn_insertar.pack(pady=5)


btn_eliminar = tk.Button(
    ventana,
    text="Dequeue",
    width=15,
    command=eliminar
)

btn_eliminar.pack(pady=5)


btn_frente = tk.Button(
    ventana,
    text="Mostrar Frente",
    width=15,
    command=ver_frente
)

btn_frente.pack(pady=5)


estructura = tk.Label(
    ventana,
    text="",
    font=("Arial", 14),
    bg="white",
    width=35,
    height=4,
    relief="solid"
)

estructura.pack(pady=20)


ventana.mainloop()