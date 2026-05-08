#include <iostream>
using namespace std;

class Pila {
private:
    int datos[100];
    int tope;

public:
    Pila() {
        tope = -1;
    }

    void push(int valor) {

        if (tope == 99) {
            cout << "La pila esta llena" << endl;
        } else {

            tope++;
            datos[tope] = valor;

            cout << "Elemento agregado" << endl;
        }
    }

    void pop() {

        if (tope == -1) {
            cout << "La pila esta vacia" << endl;
        } else {

            cout << "Elemento eliminado: " << datos[tope] << endl;

            tope--;
        }
    }

    void mostrarTope() {

        if (tope == -1) {
            cout << "La pila esta vacia" << endl;
        } else {

            cout << "Tope: " << datos[tope] << endl;
        }
    }

    void mostrar() {

        if (tope == -1) {
            cout << "La pila esta vacia" << endl;
        } else {

            cout << "\nElementos de la pila:\n";

            for (int i = tope; i >= 0; i--) {
                cout << datos[i] << endl;
            }
        }
    }
};

int main() {

    Pila p;

    int opcion, valor;

    do {

        cout << "\n===== PILA =====" << endl;
        cout << "1. Push" << endl;
        cout << "2. Pop" << endl;
        cout << "3. Mostrar pila" << endl;
        cout << "4. Mostrar tope" << endl;
        cout << "5. Salir" << endl;
        cout << "Ingrese opcion: ";
        cin >> opcion;

        switch(opcion) {

            case 1:
                cout << "Ingrese valor: ";
                cin >> valor;

                p.push(valor);
                break;

            case 2:
                p.pop();
                break;

            case 3:
                p.mostrar();
                break;

            case 4:
                p.mostrarTope();
                break;

            case 5:
                cout << "Programa finalizado" << endl;
                break;

            default:
                cout << "Opcion incorrecta" << endl;
        }

    } while(opcion != 5);

    return 0;
}