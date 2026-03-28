# main.py
from busqueda import buscar_mejor_ruta
from conocimiento import ESTACIONES_CERRADAS, obtener_estaciones, cerrar_estacion, abrir_estacion,limpiar_estaciones_cerradas
from generador import dibujar_grafo
def mostrar_ruta(ruta, costo_total):
    if not ruta:
        print("\nNo se encontró una ruta disponible.")
        return

    print("\n=== Mejor ruta encontrada ===")
    for i, (estacion, linea) in enumerate(ruta):
        if i == 0:
            print(f"Inicio: {estacion}")
        else:
            print(f"{i}. {estacion} - Línea: {linea}")

    print(f"\nTiempo total estimado: {costo_total} minutos")
    print(f"Cantidad de tramos: {len(ruta) - 1}")

def mostrar_estaciones(estaciones):
    print("\n=== Estaciones disponibles ===")
    for i, estacion in enumerate(estaciones, start=1):
        print(f"{i}. {estacion}")

def pedir_opcion(mensaje, minimo, maximo):
    while True:
        try:
            opcion = int(input(mensaje))
            if minimo <= opcion <= maximo:
                return opcion
            else:
                print(f"Error: ingrese un número entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: debe ingresar un número válido.")

def main():
    print("=== Sistema inteligente de rutas ===")
    print("Estaciones cerradas actuales:", ESTACIONES_CERRADAS if ESTACIONES_CERRADAS else "Ninguna")

    estaciones = obtener_estaciones()

    if len(estaciones) < 2:
        print("No hay suficientes estaciones disponibles para calcular una ruta.")
        return

    mostrar_estaciones(estaciones)

    opcion_origen = pedir_opcion("\nSeleccione el número de la estación de origen: ", 1, len(estaciones))
    opcion_destino = pedir_opcion("Seleccione el número de la estación de destino: ", 1, len(estaciones))

    origen = estaciones[opcion_origen - 1]
    destino = estaciones[opcion_destino - 1]

    if origen == destino:
        print("\nError: el origen y el destino no pueden ser la misma estación.")
        return

    print(f"\nOrigen seleccionado: {origen}")
    print(f"Destino seleccionado: {destino}")

    try:
        limpiar_estaciones_cerradas()  # Limpiar estaciones cerradas para la prueba

        cerrar_estacion("Héroes")  # Cerrar una estación para probar la funcionalidad
        ruta, costo = buscar_mejor_ruta(origen, destino)
        mostrar_ruta(ruta, costo)
        dibujar_grafo(ruta)
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()