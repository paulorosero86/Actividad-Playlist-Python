# ==========================================
# Árbol de Búsqueda Binaria - Playlist Musical
# ==========================================

class Nodo:
    def __init__(self, duracion):
        self.duracion = duracion
        self.izq = None
        self.der = None


class ArbolBST:

    def __init__(self):
        self.raiz = None

    # ----------------------------
    # INSERTAR
    # ----------------------------

    def insertar(self, duracion):
        self.raiz = self._insertar(self.raiz, duracion)

    def _insertar(self, nodo, duracion):

        if nodo is None:
            return Nodo(duracion)

        if duracion < nodo.duracion:
            nodo.izq = self._insertar(nodo.izq, duracion)

        elif duracion > nodo.duracion:
            nodo.der = self._insertar(nodo.der, duracion)

        return nodo

    # ----------------------------
    # BUSCAR
    # ----------------------------

    def buscar(self, duracion):
        return self._buscar(self.raiz, duracion)

    def _buscar(self, nodo, duracion):

        if nodo is None:
            return None

        if nodo.duracion == duracion:
            return nodo

        if duracion < nodo.duracion:
            return self._buscar(nodo.izq, duracion)

        return self._buscar(nodo.der, duracion)

    # ----------------------------
    # ELIMINAR
    # ----------------------------

    def eliminar(self, duracion):
        self.raiz = self._eliminar(self.raiz, duracion)

    def _eliminar(self, nodo, duracion):

        if nodo is None:
            return None

        if duracion < nodo.duracion:
            nodo.izq = self._eliminar(nodo.izq, duracion)

        elif duracion > nodo.duracion:
            nodo.der = self._eliminar(nodo.der, duracion)

        else:

            # Caso 1: Nodo hoja
            if nodo.izq is None and nodo.der is None:
                return None

            # Caso 2: Un hijo
            if nodo.izq is None:
                return nodo.der

            if nodo.der is None:
                return nodo.izq

            # Caso 3: Dos hijos
            sucesor = self._minimo(nodo.der)
            nodo.duracion = sucesor.duracion
            nodo.der = self._eliminar(nodo.der, sucesor.duracion)

        return nodo

    # ----------------------------
    # ENCONTRAR EL MENOR
    # ----------------------------

    def _minimo(self, nodo):

        while nodo.izq is not None:
            nodo = nodo.izq

        return nodo

    # ----------------------------
    # RECORRIDO INORDEN
    # ----------------------------

    def inorden(self):
        self._inorden(self.raiz)
        print()

    def _inorden(self, nodo):

        if nodo is not None:
            self._inorden(nodo.izq)
            print(nodo.duracion, end=" ")
            self._inorden(nodo.der)
# ----------------------------
    # CALCULAR TIEMPO TOTAL
    # ----------------------------

    def calcular_tiempo_total(self):
        return self._calcular_tiempo_total(self.raiz)

    def _calcular_tiempo_total(self, nodo):

        if nodo is None:
            return 0

        return (
            nodo.duracion
            + self._calcular_tiempo_total(nodo.izq)
            + self._calcular_tiempo_total(nodo.der)
        )

    # ----------------------------
    # RECOMENDAR CANCIÓN PERFECTA
    # ----------------------------

    def recomendar_cancion_perfecta(self, segundos_disponibles):

        actual = self.raiz
        mejor = None

        while actual is not None:

            if mejor is None:
                mejor = actual

            elif abs(actual.duracion - segundos_disponibles) < abs(mejor.duracion - segundos_disponibles):
                mejor = actual

            if segundos_disponibles < actual.duracion:
                actual = actual.izq

            elif segundos_disponibles > actual.duracion:
                actual = actual.der

            else:
                return actual.duracion

        return mejor.duracion

    # ----------------------------
    # FILTRAR CANCIONES CORTAS
    # ----------------------------

    def filtrar_canciones_cortas(self, duracion_minima):
        self.raiz = self._filtrar(self.raiz, duracion_minima)

    def _filtrar(self, nodo, minimo):

        if nodo is None:
            return None

        nodo.izq = self._filtrar(nodo.izq, minimo)
        nodo.der = self._filtrar(nodo.der, minimo)

        if nodo.duracion < minimo:
            return self._eliminar(nodo, nodo.duracion)

        return nodo
    
     # ----------------------------
    # FUNCIÓN PERSONALIZADA
    # Contar canciones del árbol
    # ----------------------------

    def contar_canciones(self):
        return self._contar_canciones(self.raiz)

    def _contar_canciones(self, nodo):

        if nodo is None:
            return 0

        return (
            1
            + self._contar_canciones(nodo.izq)
            + self._contar_canciones(nodo.der)
        )

# ==========================================
# PRUEBA DEL PROGRAMA
# ==========================================

arbol = ArbolBST()

arbol.insertar(210)
arbol.insertar(180)
arbol.insertar(250)
arbol.insertar(160)
arbol.insertar(190)
arbol.insertar(230)
arbol.insertar(270)

print("Canciones ordenadas por duración:")
arbol.inorden()

busqueda = arbol.buscar(190)

if busqueda:
    print("Canción encontrada:", busqueda.duracion, "segundos")
else:
    print("Canción no encontrada")

print("\nEliminando canción de 180 segundos...")

arbol.eliminar(180)

print("Árbol actualizado:")
arbol.inorden()
print("\nTiempo total de la playlist:")
print(arbol.calcular_tiempo_total(), "segundos")

print("\nRecomendación para 200 segundos:")
print(arbol.recomendar_cancion_perfecta(200), "segundos")

print("\nFiltrando canciones menores a 200 segundos...")

arbol.filtrar_canciones_cortas(200)

print("Árbol después del filtro:")
arbol.inorden()
print("\nNúmero de canciones en el árbol:")
print(arbol.contar_canciones())