import tkinter as tk
from tkinter import messagebox

class Pila:

    def __init__(self):
        self.datos = []

    def push(self, valor):

        self.datos.append(valor)

    def pop(self):

        if len(self.datos) == 0:
            return None

        return self.datos.pop()

    def mostrar_tope(self):

        if len(self.datos) == 0:
            return None

        return self.datos[-1]

    def obtener_pila(self):

        texto = ""

        for elemento in reversed(self.datos):

            texto += str(elemento) + "\n"

        return texto


pila = Pila()


def insertar():

    valor = entrada.get()

    if valor != "":

        pila.push(valor)

        entrada.delete(0, tk.END)

        actualizar_pila()


def eliminar():

    eliminado = pila.pop()

    if eliminado is None:

        messagebox.showinfo("Pila", "La pila esta vacia")

    else:

        messagebox.showinfo(
            "Pila",
            f"Elemento eliminado: {eliminado}"
        )

    actualizar_pila()


def ver_tope():

    tope = pila.mostrar_tope()

    if tope is None:

        messagebox.showinfo("Pila", "La pila esta vacia")

    else:

        messagebox.showinfo("Pila", f"Tope: {tope}")


def actualizar_pila():

    texto = pila.obtener_pila()

    estructura.config(text=texto)


ventana = tk.Tk()

ventana.title("Pila")

ventana.geometry("300x450")


titulo = tk.Label(
    ventana,
    text="ESTRUCTURA PILA",
    font=("Arial", 14)
)

titulo.pack(pady=10)


entrada = tk.Entry(ventana)

entrada.pack(pady=10)


btn_insertar = tk.Button(
    ventana,
    text="Push",
    width=15,
    command=insertar
)

btn_insertar.pack(pady=5)


btn_eliminar = tk.Button(
    ventana,
    text="Pop",
    width=15,
    command=eliminar
)

btn_eliminar.pack(pady=5)


btn_tope = tk.Button(
    ventana,
    text="Mostrar Tope",
    width=15,
    command=ver_tope
)

btn_tope.pack(pady=5)


estructura = tk.Label(
    ventana,
    text="",
    font=("Arial", 14),
    bg="white",
    width=10,
    height=10,
    relief="solid"
)

estructura.pack(pady=20)


ventana.mainloop()