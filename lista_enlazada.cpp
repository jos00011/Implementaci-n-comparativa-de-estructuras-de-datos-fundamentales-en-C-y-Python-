#include <iostream>
using namespace std;

struct Nodo {

    int dato;
    Nodo* siguiente;
};

class Lista {
private:

    Nodo* cabeza;

public:

    Lista() {
        cabeza = NULL;
    }

    void insertarInicio(int valor) {

        Nodo* nuevo = new Nodo();

        nuevo->dato = valor;
        nuevo->siguiente = cabeza;

        cabeza = nuevo;

        cout << "Elemento insertado al inicio" << endl;
    }

    void insertarFinal(int valor) {

        Nodo* nuevo = new Nodo();

        nuevo->dato = valor;
        nuevo->siguiente = NULL;

        if (cabeza == NULL) {

            cabeza = nuevo;

        } else {

            Nodo* aux = cabeza;

            while (aux->siguiente != NULL) {
                aux = aux->siguiente;
            }

            aux->siguiente = nuevo;
        }

        cout << "Elemento insertado al final" << endl;
    }

    void eliminarInicio() {

        if (cabeza == NULL) {

            cout << "La lista esta vacia" << endl;

        } else {

            Nodo* aux = cabeza;

            cout << "Elemento eliminado: " << aux->dato << endl;

            cabeza = cabeza->siguiente;

            delete aux;
        }
    }

    void mostrar() {

        if (cabeza == NULL) {

            cout << "La lista esta vacia" << endl;

        } else {

            Nodo* aux = cabeza;

            cout << "\nLista enlazada:\n";

            while (aux != NULL) {

                cout << aux->dato << " -> ";

                aux = aux->siguiente;
            }

            cout << "NULL" << endl;
        }
    }
};

int main() {

    Lista l;

    int opcion, valor;

    do {

        cout << "\n===== LISTA ENLAZADA =====" << endl;
        cout << "1. Insertar al inicio" << endl;
        cout << "2. Insertar al final" << endl;
        cout << "3. Eliminar inicio" << endl;
        cout << "4. Mostrar lista" << endl;
        cout << "5. Salir" << endl;
        cout << "Ingrese opcion: ";
        cin >> opcion;

        switch(opcion) {

            case 1:
                cout << "Ingrese valor: ";
                cin >> valor;

                l.insertarInicio(valor);
                break;

            case 2:
                cout << "Ingrese valor: ";
                cin >> valor;

                l.insertarFinal(valor);
                break;

            case 3:
                l.eliminarInicio();
                break;

            case 4:
                l.mostrar();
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