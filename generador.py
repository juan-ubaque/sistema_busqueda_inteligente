# visualizacion.py

import networkx as nx
import matplotlib.pyplot as plt
from conocimiento import CONEXIONES, ESTACIONES_CERRADAS

def construir_grafo():
    G = nx.Graph()

    for origen, destino, linea, tiempo in CONEXIONES:
        G.add_node(origen)
        G.add_node(destino)
        G.add_edge(origen, destino, linea=linea, tiempo=tiempo)

    return G

def dibujar_grafo(ruta=None):
    G = construir_grafo()

    # Posiciones automáticas de los nodos
    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(14, 8))
    plt.title("Sistema de Transporte Masivo", fontsize=14)

    # Colores de nodos
    node_colors = []
    for nodo in G.nodes():
        if nodo in ESTACIONES_CERRADAS:
            node_colors.append("red")
        elif ruta and nodo in [est for est, _ in ruta]:
            node_colors.append("gold")
        else:
            node_colors.append("lightblue")

    # Aristas de la ruta
    ruta_edges = set()
    if ruta and len(ruta) > 1:
        estaciones_ruta = [est for est, _ in ruta]
        for i in range(len(estaciones_ruta) - 1):
            a = estaciones_ruta[i]
            b = estaciones_ruta[i + 1]
            ruta_edges.add((a, b))
            ruta_edges.add((b, a))

    # Colores de aristas
    edge_colors = []
    edge_widths = []
    for u, v in G.edges():
        if (u, v) in ruta_edges:
            edge_colors.append("orange")
            edge_widths.append(3)
        else:
            edge_colors.append("gray")
            edge_widths.append(1.5)

    # Dibujar nodos y aristas
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=1800)
    nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=edge_widths)
    nx.draw_networkx_labels(G, pos, font_size=9, font_weight="bold")

    # Etiquetas en aristas: línea y tiempo
    edge_labels = {}
    for u, v, data in G.edges(data=True):
        edge_labels[(u, v)] = f"{data['linea']} / {data['tiempo']} min"

    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)

    # Leyenda simple
    print("Leyenda:")
    print("- Azul claro: estación disponible")
    print("- Rojo: estación cerrada")
    print("- Amarillo: estación perteneciente a la ruta encontrada")
    print("- Naranja: conexión usada en la ruta")

    plt.axis("off")
    plt.tight_layout()
    plt.show()



# dibujar_grafo()