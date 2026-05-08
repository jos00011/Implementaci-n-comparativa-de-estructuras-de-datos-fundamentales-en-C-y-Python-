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

        print("Elemento insertado al inicio")

    def insertar_final(self, valor):

        nuevo = Nodo(valor)

        if self.cabeza is None:

            self.cabeza = nuevo

        else:

            aux = self.cabeza

            while aux.siguiente is not None:

                aux = aux.siguiente

            aux.siguiente = nuevo

        print("Elemento insertado al final")

    def eliminar_inicio(self):

        if self.cabeza is None:

            print("La lista esta vacia")

        else:

            eliminado = self.cabeza.dato

            self.cabeza = self.cabeza.siguiente

            print("Elemento eliminado:", eliminado)

    def mostrar(self):

        if self.cabeza is None:

            print("La lista esta vacia")

        else:

            aux = self.cabeza

            print("\nLista enlazada:")

            while aux is not None:

                print(aux.dato, end=" -> ")

                aux = aux.siguiente

            print("None")


l = Lista()

while True:

    print("\n===== LISTA ENLAZADA =====")
    print("1. Insertar al inicio")
    print("2. Insertar al final")
    print("3. Eliminar inicio")
    print("4. Mostrar lista")
    print("5. Salir")

    opcion = int(input("Ingrese opcion: "))

    if opcion == 1:

        valor = int(input("Ingrese valor: "))

        l.insertar_inicio(valor)

    elif opcion == 2:

        valor = int(input("Ingrese valor: "))

        l.insertar_final(valor)

    elif opcion == 3:

        l.eliminar_inicio()

    elif opcion == 4:

        l.mostrar()

    elif opcion == 5:

        print("Programa finalizado")
        break

    else:

        print("Opcion incorrecta")