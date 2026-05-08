import tkinter as tk
from tkinter import messagebox

class Nodo:

    def __init__(self, dato):

        self.dato = dato
        self.siguiente = None


class Lista:

    def __init__(self):

        self.cabeza = None

    def insertar_inicio(self, valor):

        nuevo = Nodo(valor)

        nuevo.siguiente = self.cabeza

        self.cabeza = nuevo

    def insertar_final(self, valor):

        nuevo = Nodo(valor)

        if self.cabeza is None:

            self.cabeza = nuevo

        else:

            aux = self.cabeza

            while aux.siguiente is not None:

                aux = aux.siguiente

            aux.siguiente = nuevo

    def eliminar_inicio(self):

        if self.cabeza is None:
            return None

        eliminado = self.cabeza.dato

        self.cabeza = self.cabeza.siguiente

        return eliminado

    def obtener_lista(self):

        if self.cabeza is None:
            return "Lista vacia"

        texto = ""

        aux = self.cabeza

        while aux is not None:

            texto += str(aux.dato) + " -> "

            aux = aux.siguiente

        texto += "NULL"

        return texto


lista = Lista()


def insertar_inicio():

    valor = entrada.get()

    if valor != "":

        lista.insertar_inicio(valor)

        entrada.delete(0, tk.END)

        actualizar_lista()


def insertar_final():

    valor = entrada.get()

    if valor != "":

        lista.insertar_final(valor)

        entrada.delete(0, tk.END)

        actualizar_lista()


def eliminar_inicio():

    eliminado = lista.eliminar_inicio()

    if eliminado is None:

        messagebox.showinfo(
            "Lista",
            "La lista esta vacia"
        )

    else:

        messagebox.showinfo(
            "Lista",
            f"Elemento eliminado: {eliminado}"
        )

    actualizar_lista()


def actualizar_lista():

    texto = lista.obtener_lista()

    estructura.config(text=texto)


ventana = tk.Tk()

ventana.title("Lista Enlazada")

ventana.geometry("600x350")


titulo = tk.Label(
    ventana,
    text="LISTA ENLAZADA SIMPLE",
    font=("Arial", 14)
)

titulo.pack(pady=10)


entrada = tk.Entry(ventana)

entrada.pack(pady=10)


btn_inicio = tk.Button(
    ventana,
    text="Insertar al Inicio",
    width=20,
    command=insertar_inicio
)

btn_inicio.pack(pady=5)


btn_final = tk.Button(
    ventana,
    text="Insertar al Final",
    width=20,
    command=insertar_final
)

btn_final.pack(pady=5)


btn_eliminar = tk.Button(
    ventana,
    text="Eliminar Inicio",
    width=20,
    command=eliminar_inicio
)

btn_eliminar.pack(pady=5)


estructura = tk.Label(
    ventana,
    text="",
    font=("Arial", 14),
    bg="white",
    width=45,
    height=4,
    relief="solid"
)

estructura.pack(pady=20)


ventana.mainloop()