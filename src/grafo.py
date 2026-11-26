from collections import deque


class GrafoDirigido:
    """Grafo dirigido usado para representar rutas de flujo entre etapas."""

    def __init__(self):
        self._adyacencias = {}

    def agregar_vertice(self, vertice):
        if vertice not in self._adyacencias:
            self._adyacencias[vertice] = set()

    def agregar_arista(self, origen, destino):
        self.agregar_vertice(origen)
        self.agregar_vertice(destino)
        self._adyacencias[origen].add(destino)

    def vecinos(self, vertice):
        if vertice not in self._adyacencias:
            return set()
        return set(self._adyacencias[vertice])

    def ruta_mas_corta(self, origen, destino):
        """Devuelve la ruta mínima por número de aristas o None si no existe."""
        if origen not in self._adyacencias or destino not in self._adyacencias:
            return None

        cola = deque([[origen]])
        visitados = {origen}

        while cola:
            ruta = cola.popleft()
            actual = ruta[-1]
            if actual == destino:
                return ruta

            for vecino in sorted(self._adyacencias[actual]):
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(ruta + [vecino])

        return None
