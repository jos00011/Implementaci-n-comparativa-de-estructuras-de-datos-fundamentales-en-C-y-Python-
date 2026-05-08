class Pila:

    def __init__(self):
        self.datos = []

    def push(self, valor):

        self.datos.append(valor)

        print("Elemento agregado")

    def pop(self):

        if len(self.datos) == 0:

            print("La pila esta vacia")

        else:

            eliminado = self.datos.pop()

            print("Elemento eliminado:", eliminado)

    def mostrar_tope(self):

        if len(self.datos) == 0:

            print("La pila esta vacia")

        else:

            print("Tope:", self.datos[-1])

    def mostrar(self):

        if len(self.datos) == 0:

            print("La pila esta vacia")

        else:

            print("\nElementos de la pila:")

            for i in range(len(self.datos)-1, -1, -1):
                print(self.datos[i])


p = Pila()

while True:

    print("\n===== PILA =====")
    print("1. Push")
    print("2. Pop")
    print("3. Mostrar pila")
    print("4. Mostrar tope")
    print("5. Salir")

    opcion = int(input("Ingrese opcion: "))

    if opcion == 1:

        valor = int(input("Ingrese valor: "))

        p.push(valor)

    elif opcion == 2:

        p.pop()

    elif opcion == 3:

        p.mostrar()

    elif opcion == 4:

        p.mostrar_tope()

    elif opcion == 5:

        print("Programa finalizado")
        break

    else:

        print("Opcion incorrecta")