#include <iostream>
using namespace std;

class Cola {
private:
    int datos[100];
    int frente;
    int fin;

public:
    Cola() {
        frente = 0;
        fin = -1;
    }

    void enqueue(int valor) {

        if (fin == 99) {
            cout << "La cola esta llena" << endl;
        } else {

            fin++;
            datos[fin] = valor;

            cout << "Elemento agregado" << endl;
        }
    }

    void dequeue() {

        if (frente > fin) {
            cout << "La cola esta vacia" << endl;
        } else {

            cout << "Elemento eliminado: " << datos[frente] << endl;

            frente++;
        }
    }

    void mostrarFrente() {

        if (frente > fin) {
            cout << "La cola esta vacia" << endl;
        } else {

            cout << "Frente: " << datos[frente] << endl;
        }
    }

    void mostrar() {

        if (frente > fin) {
            cout << "La cola esta vacia" << endl;
        } else {

            cout << "\nElementos de la cola:\n";

            for (int i = frente; i <= fin; i++) {
                cout << datos[i] << endl;
            }
        }
    }
};

int main() {

    Cola c;

    int opcion, valor;

    do {

        cout << "\n===== COLA =====" << endl;
        cout << "1. Enqueue" << endl;
        cout << "2. Dequeue" << endl;
        cout << "3. Mostrar cola" << endl;
        cout << "4. Mostrar frente" << endl;
        cout << "5. Salir" << endl;
        cout << "Ingrese opcion: ";
        cin >> opcion;

        switch(opcion) {

            case 1:
                cout << "Ingrese valor: ";
                cin >> valor;

                c.enqueue(valor);
                break;

            case 2:
                c.dequeue();
                break;

            case 3:
                c.mostrar();
                break;

            case 4:
                c.mostrarFrente();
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