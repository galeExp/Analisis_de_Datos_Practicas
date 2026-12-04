# ============================================================
# LISTA CIRCULAR SIMPLE EN PYTHON
# ============================================================
# Una lista circular es una lista enlazada donde el último nodo
# no apunta a None, sino que conecta con el primer nodo (cabeza),
# formando un anillo cerrado.
# ============================================================


class NodoSimple:
    """
    Clase Nodo: unidad básica de almacenamiento.
    Cada nodo tiene dos partes:
      - dato: el valor que guarda (ej: 10, 20, 30)
      - siguiente: referencia al siguiente nodo (inicia en None)
    """
    def __init__(self, dato):
        self.dato = dato           # Almacena el valor del elemento
        self.siguiente = None      # Apunta al siguiente nodo (None = sin siguiente aún)


class ListaCircularSimple:
    """
    Clase gestora de la lista circular.
    Mantiene una referencia 'cabeza' al primer nodo de la lista.
    """
    def __init__(self):
        self.cabeza = None  # Lista vacía al inicio (no hay nodos)

    # --------------------------------------------------------
    # MÉTODO: insertar_final
    # --------------------------------------------------------
    # Agrega un nuevo nodo al final de la lista.
    # El nuevo nodo apuntará a la cabeza, cerrando el ciclo.
    # --------------------------------------------------------
    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)  # Creamos el nuevo nodo con el dato

        # CASO 1: Lista vacía (primer nodo)
        if not self.cabeza:
            self.cabeza = nuevo              # La cabeza apunta al nuevo nodo
            nuevo.siguiente = self.cabeza    # El nodo apunta a sí mismo (cierra el ciclo)
            return                           # Terminamos, no hay más que hacer

        # CASO 2: Lista con elementos
        # Buscamos el último nodo (aquel cuyo 'siguiente' es la cabeza)
        actual = self.cabeza
        while actual.siguiente != self.cabeza:  # Mientras no lleguemos al último
            actual = actual.siguiente            # Avanzamos al siguiente nodo

        # Una vez en el último nodo:
        actual.siguiente = nuevo           # El último nodo ahora apunta al nuevo
        nuevo.siguiente = self.cabeza      # El nuevo nodo apunta a la cabeza (cierra el ciclo)

    # --------------------------------------------------------
    # MÉTODO: mostrar
    # --------------------------------------------------------
    # Recorre la lista desde la cabeza e imprime todos los valores
    # hasta volver al nodo inicial.
    # --------------------------------------------------------
    def mostrar(self):
        # Si la lista está vacía
        if not self.cabeza:
            print("Lista vacía")
            return

        elementos = []          # Lista auxiliar para guardar los valores como texto
        actual = self.cabeza    # Empezamos a recorrer desde el primer nodo

        while True:             # Bucle infinito (se detiene con 'break')
            elementos.append(str(actual.dato))  # Guardamos el dato actual como texto
            actual = actual.siguiente           # Avanzamos al siguiente nodo

            # Si volvimos a la cabeza, hemos completado el ciclo
            if actual == self.cabeza:
                break  # Salimos del bucle

        # Imprimimos todos los elementos separados por " -> "
        # y al final indicamos que vuelve al primer valor
        print(" -> ".join(elementos) + " -> (vuelve a " + str(self.cabeza.dato) + ")")


# ============================================================
# PRUEBA DE LA LISTA CIRCULAR
# ============================================================

# 1. Creamos una lista circular vacía
lcs = ListaCircularSimple()

# 2. Insertamos los valores 10, 20 y 30 uno por uno al final
for valor in [10, 20, 30]:
    lcs.insertar_final(valor)

# 3. Mostramos el contenido de la lista
lcs.mostrar()

# SALIDA ESPERADA:
# 10 -> 20 -> 30 -> (vuelve a 10)
#
# ESTRUCTURA FINAL EN MEMORIA:
#        cabeza
#          ↓
#    ┌──────────┐
#    │ dato: 10 │──┐
#    └──────────┘  │
#          ↑       │
#          │       ↓
#    ┌──────────┐  ┌──────────┐
#    │ dato: 30 │  │ dato: 20 │
#    └──────────┘  └──────────┘
#          ↑             │
#          └─────────────┘
#     (30.siguiente apunta de vuelta a 10, cerrando el ciclo )
