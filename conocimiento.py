# conocimiento.py

ESTACIONES_CERRADAS = set()

CONEXIONES = [
    ("Portal Norte", "Calle 100", "L1", 8),
    ("Calle 100", "Héroes", "L1", 5),
    ("Héroes", "Calle 72", "L1", 4),
    ("Calle 72", "Calle 63", "L1", 3),
    ("Calle 63", "Calle 45", "L1", 4),
    ("Calle 45", "Av. Jiménez", "L1", 6),

    ("Portal Norte", "Suba", "L2", 10),
    ("Suba", "Av. Chile", "L2", 7),
    ("Av. Chile", "Calle 72", "L2", 5),
    ("Calle 72", "Museo Nacional", "L2", 6),
    ("Museo Nacional", "Av. Jiménez", "L2", 4),

    ("Héroes", "NQS Calle 75", "L3", 6),
    ("NQS Calle 75", "Calle 45", "L3", 7),
]

def obtener_conexiones_bidireccionales():
    conexiones = []
    for origen, destino, linea, tiempo in CONEXIONES:
        conexiones.append((origen, destino, linea, tiempo))
        conexiones.append((destino, origen, linea, tiempo))
    return conexiones

def conexion_valida(origen, destino):
    return origen not in ESTACIONES_CERRADAS and destino not in ESTACIONES_CERRADAS

def costo_transbordo(linea_actual, nueva_linea):
    if linea_actual is None:
        return 0
    return 4 if linea_actual != nueva_linea else 0

def obtener_vecinos(estacion):
    vecinos = []
    for origen, destino, linea, tiempo in obtener_conexiones_bidireccionales():
        if origen == estacion and conexion_valida(origen, destino):
            vecinos.append((destino, linea, tiempo))
    return vecinos

def obtener_estaciones():
    estaciones = set()
    for origen, destino, _, _ in CONEXIONES:
        if origen not in ESTACIONES_CERRADAS:
            estaciones.add(origen)
        if destino not in ESTACIONES_CERRADAS:
            estaciones.add(destino)
    return sorted(estaciones)


def cerrar_estacion(estacion):
    ESTACIONES_CERRADAS.add(estacion)

def abrir_estacion(estacion):
    ESTACIONES_CERRADAS.discard(estacion)

def limpiar_estaciones_cerradas():
    ESTACIONES_CERRADAS.clear()