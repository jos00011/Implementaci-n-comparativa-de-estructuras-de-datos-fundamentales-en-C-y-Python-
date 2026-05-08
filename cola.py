class Cola:

    def __init__(self):
        self.datos = []

    def enqueue(self, valor):

        self.datos.append(valor)

        print("Elemento agregado")

    def dequeue(self):

        if len(self.datos) == 0:

            print("La cola esta vacia")

        else:

            eliminado = self.datos.pop(0)

            print("Elemento eliminado:", eliminado)

    def mostrar_frente(self):

        if len(self.datos) == 0:

            print("La cola esta vacia")

        else:

            print("Frente:", self.datos[0])

    def mostrar(self):

        if len(self.datos) == 0:

            print("La cola esta vacia")

        else:

            print("\nElementos de la cola:")

            for elemento in self.datos:
                print(elemento)


c = Cola()

while True:

    print("\n===== COLA =====")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Mostrar cola")
    print("4. Mostrar frente")
    print("5. Salir")

    opcion = int(input("Ingrese opcion: "))

    if opcion == 1:

        valor = int(input("Ingrese valor: "))

        c.enqueue(valor)

    elif opcion == 2:

        c.dequeue()

    elif opcion == 3:

        c.mostrar()

    elif opcion == 4:

        c.mostrar_frente()

    elif opcion == 5:

        print("Programa finalizado")
        break

    else:

        print("Opcion incorrecta")