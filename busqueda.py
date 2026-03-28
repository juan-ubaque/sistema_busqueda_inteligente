# busqueda.py

import heapq
from conocimiento import obtener_vecinos, ESTACIONES_CERRADAS

def reconstruir_ruta(padres, estado_final):
    ruta = []
    actual = estado_final
    while actual is not None:
        estacion, linea = actual
        ruta.append((estacion, linea))
        actual = padres.get(actual)
    ruta.reverse()
    return ruta


def buscar_mejor_ruta(origen, destino):
    """
    Devuelve:
    - ruta: lista de (estacion, linea)
    - costo_total: tiempo total estimado
    """

    if origen in ESTACIONES_CERRADAS:
        raise ValueError(f"La estación de origen '{origen}' está cerrada.")

    if destino in ESTACIONES_CERRADAS:
        raise ValueError(f"La estación de destino '{destino}' está cerrada.")

    # Estado = (costo acumulado, estacion actual, linea actual)
    cola = [(0, origen, None)]
    visitados = {}
    padres = {(origen, None): None}

    while cola:
        costo_actual, estacion_actual, linea_actual = heapq.heappop(cola)

        estado_actual = (estacion_actual, linea_actual)

        if estado_actual in visitados and visitados[estado_actual] <= costo_actual:
            continue

        visitados[estado_actual] = costo_actual

        if estacion_actual == destino:
            ruta = reconstruir_ruta(padres, estado_actual)
            return ruta, costo_actual

        for vecino, nueva_linea, tiempo in obtener_vecinos(estacion_actual):
            penalizacion = 0 if linea_actual is None else (4 if linea_actual != nueva_linea else 0)
            nuevo_costo = costo_actual + tiempo + penalizacion
            nuevo_estado = (vecino, nueva_linea)

            if nuevo_estado not in visitados or nuevo_costo < visitados.get(nuevo_estado, float("inf")):
                padres[nuevo_estado] = estado_actual
                heapq.heappush(cola, (nuevo_costo, vecino, nueva_linea))

    return None, float("inf")