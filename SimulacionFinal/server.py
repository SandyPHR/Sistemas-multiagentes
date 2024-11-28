"""
Descripción: Configuración del servidor para la visualización de la simulación de la ciudad. 
Utiliza Flask para crear una API que interactúa con el modelo de la ciudad y Mesa para la visualización 
de los agentes en una cuadrícula. Define las funciones de representación de los agentes y configura 
el servidor modular para ejecutar y visualizar la simulación.

Autores: 
Sandra Paulina Herrera Rebolledo  A01798452 
Fernanda Ponce Maciel  A01799293
Ian Alexei Martínez Armendáriz  A01753288
Lorena Abigail Solís de los Santos  A01746602
Andrea Doce Murillo  A01799931
Fecha de creación/modificación: 15/11/2024
"""

from flask import Flask
from mesa.visualization.modules import CanvasGrid
from mesa.visualization.ModularVisualization import ModularServer
from model import CityModel


estacionamientos = {
    1: (2, 14),
    2: (3, 21),
    3: (3, 6),
    4: (4, 12),
    5: (4, 3),
    6: (5, 17),
    7: (8, 15),
    8: (9, 2),
    9: (10, 19),
    10: (10, 12),
    11: (10, 7),
    12: (17, 21),
    13: (17, 6),
    14: (17, 4),
    15: (20, 18),
    16: (20, 15),
    17: (20, 4),
}

# Definir direcciones específicas de las calles
street_directions = {
    # Horizontal derecha (→)
    (0, 0): {"E"}, (1, 0): {"E"}, (2, 0): {"E"}, (3, 0): {"E"}, (4, 0): {"E"}, (5, 0): {"E"}, 
    (6, 0): {"E"}, (7, 0): {"E"}, (8, 0): {"E"}, (9, 0): {"E"}, (10, 0): {"E"}, (11, 0): {"E"}, 
    (12, 0): {"E"}, (13, 0): {"E"}, (14, 0): {"E"}, (15, 0): {"E"}, (16, 0): {"E"}, (17, 0): {"E"}, 
    (18, 0): {"E"}, (19, 0): {"E"}, (20, 0): {"E"}, (21, 0): {"E"}, (22, 0): {"E"}, (23, 0): {"E"},
    (0, 1): {"E"}, (1, 1): {"E"}, (2, 1): {"E"}, (3, 1): {"E"}, (4, 1): {"E"}, (5, 1): {"E"},
    (6, 1): {"E"}, (7, 1): {"E"}, (8, 1): {"E"}, (10, 1): {"E"}, (11, 1): {"E"},
    (12, 1): {"E"}, (13, 1): {"E"}, (16, 1): {"E"}, (17, 1): {"E"},
    (19, 1): {"E"}, (20, 1): {"E"}, (21, 1): {"E"}, (23, 1): {"E"},
    (8, 4): {"E"}, (9, 4): {"E"}, (10, 4): {"E"}, (11, 4): {"E"},
    (8, 5): {"E"}, (9, 5): {"E"}, (10, 5): {"E"}, (11, 5): {"E"},
    (2, 8): {"E"}, (3, 8): {"E"}, (4, 8): {"E"}, (5, 8): {"E"}, (6, 8): {"E"}, (7, 8): {"E"}, 
    (8, 8): {"E"}, (9, 8): {"E"}, (10, 8): {"E"}, (11, 8): {"E"}, 
    (2, 9): {"E"}, (3, 9): {"E"}, (4, 9): {"E"}, (5, 9): {"E"}, (6, 9): {"E"}, (7, 9): {"E"},
    (8, 9): {"E"}, (9, 9): {"E"}, (10, 9): {"E"}, (11, 9): {"E"},
    (16, 8): {"E"}, (17, 8): {"E"}, (18, 8): {"E"}, (19, 8): {"E"}, (20, 8): {"E"}, (21, 8): {"E"},
    (16, 9): {"E"}, (17, 9): {"E"}, (18, 9): {"E"}, (19, 9): {"E"}, (20, 9): {"E"}, (21, 9): {"E"}, 
    (14, 8): {"E"}, (12,8): {"E"}, (13, 8): {"E"}, 

    # Horizontal izquierda (←)
    (2, 4): {"W"}, (3, 4): {"W"}, (4, 4): {"W"}, (5, 4): {"W"},
    (2, 5): {"W"}, (3, 5): {"W"}, (4, 5): {"W"}, (5, 5): {"W"},
    (8, 17): {"W"}, (9, 17): {"W"}, (10, 17): {"W"}, (11, 17): {"W"},
    (8, 18): {"W"}, (9, 18): {"W"}, (10, 18): {"W"}, (11, 18): {"W"},
    (2, 10): {"W"}, (3, 10): {"W"}, (4, 10): {"W"}, (5, 10): {"W"}, (6, 10): {"W"}, (7, 10): {"W"}, 
    (8, 10): {"W"}, (9, 10): {"W"}, (10, 10): {"W"}, (11, 10): {"W"},
    (2, 11): {"W"}, (3, 11): {"W"}, (4, 11): {"W"}, (5, 11): {"W"}, (6, 11): {"W"}, (7, 11): {"W"},
    (8, 11): {"W"}, (9, 11): {"W"}, (10, 11): {"W"}, (11, 11): {"W"},
    (16, 10): {"W"}, (17, 10): {"W"}, (18, 10): {"W"}, (19, 10): {"W"}, (20, 10): {"W"}, (21, 10): {"W"},
    (16, 11): {"W"}, (17, 11): {"W"}, (18, 11): {"W"}, (19, 11): {"W"}, (21, 11): {"W"},
    (16, 16) : {"W"}, (17, 16) : {"W"}, (18, 16) : {"W"}, (19, 16) : {"W"}, (20, 16) : {"W"}, (21, 16) : {"W"},
    (16, 17) : {"W"}, (17, 17) : {"W"}, (18, 17) : {"W"}, (19, 17) : {"W"}, (20, 17) : {"W"}, (21, 17) : {"W"},
    (0, 22): {"W"}, (2, 22): {"W"}, (3, 22): {"W"}, (4, 22): {"W"}, (5, 22): {"W"},
    (6, 22): {"W"}, (7, 22): {"W"}, (8, 22): {"W"}, (9, 22): {"W"}, (10, 22): {"W"}, (11, 22): {"W"},
    (12, 22): {"W"}, (13, 22): {"W"}, (14, 22): {"W"}, (15, 22): {"W"}, (16, 22): {"W"}, (17, 22): {"W"},
    (18, 22): {"W"}, (19, 22): {"W"}, (20, 22): {"W"}, (21, 22): {"W"},
    (0, 23): {"W"}, (1, 23): {"W"}, (2, 23): {"W"}, (3, 23): {"W"}, (4, 23): {"W"}, (5, 23): {"W"},
    (6, 23): {"W"}, (7, 23): {"W"}, (8, 23): {"W"}, (9, 23): {"W"}, (10, 23): {"W"}, (11, 23): {"W"},
    (12, 23): {"W"}, (13, 23): {"W"}, (14, 23): {"W"}, (15, 23): {"W"}, (16, 23): {"W"}, (17, 23): {"W"},
    (18, 23): {"W"}, (19, 23): {"W"}, 
    (13, 11): {"W"}, (12, 10): {"W"}, (14, 11): {"W"}, (15, 11): {"W"}, (2,14): {"W"}, (8,15): {"W"}, (20,4): {"W"},
    (22, 22): {"W"}, (23, 22): {"W"},

    # Vertical arriba (↑)
    (6, 12): {"N"}, (7, 12): {"N"}, (6, 13): {"N"}, (7, 13): {"N"}, 
    (6, 14): {"N"}, (7, 14): {"N"}, (6, 15): {"N"}, (7, 15): {"N"},
    (6, 16): {"N"}, (7, 16): {"N"}, (6, 17): {"N"}, (7, 17): {"N"},
    (6, 18): {"N"}, (7, 18): {"N"}, (6, 19): {"N"}, (7, 19): {"N"},
    (6, 20): {"N"}, (7, 20): {"N"}, (6, 21): {"N"}, (7, 21): {"N"},
    (18, 2): {"N"}, (19, 2): {"N"}, (18, 3): {"N"}, (19, 3): {"N"},
    (18, 5): {"N"}, (19, 5): {"N"},
    (19, 6): {"N"}, (18, 7): {"N"}, (19, 7): {"N"},
    (22, 2): {"N"}, (23, 2): {"N"}, (22, 3): {"N"}, (23, 3): {"N"},
    (22, 4): {"N"}, (23, 4): {"N"}, (22, 5): {"N"}, (23, 5): {"N"},
    (22, 6): {"N"}, (23, 6): {"N"}, (22, 7): {"N"}, (23, 7): {"N"},
    (22, 8): {"N"}, (23, 8): {"N"}, (22, 9): {"N"}, (23, 9): {"N"},
    (22, 10): {"N"}, (23, 10): {"N"}, (23, 11): {"N"},
    (22, 12): {"N"}, (23, 12): {"N"}, (22, 13): {"N"}, (23, 13): {"N"},
    (22, 14): {"N"}, (23, 14): {"N"}, (22, 15): {"N"}, (23, 15): {"N"},
    (23, 16): {"N"}, (23, 17): {"N"},
    (22, 18): {"N"}, (23, 18): {"N"}, (22, 19): {"N"}, (23, 19): {"N"},
    (22, 20): {"N"}, (23, 20): {"N"}, (22, 21): {"N"}, (23, 21): {"N"},
    (14, 2): {"N"}, (15, 2): {"N"}, (14, 3): {"N"}, (15, 3): {"N"},
    (14, 4): {"N"}, (15, 4): {"N"}, (14, 5): {"N"}, (15, 5): {"N"},
    (14, 6): {"N"}, (15, 6): {"N"}, (14, 7): {"N"}, (15, 7): {"N"},
    (14, 12): {"N"}, (15, 12): {"N"}, (14, 13): {"N"}, (15, 13): {"N"},
    (14, 14): {"N"}, (15, 14): {"N"}, (14, 15): {"N"}, (15, 15): {"N"},
    (14, 16): {"N"}, (15, 16): {"N"}, (14,17): {"N"}, (15, 17): {"N"},
    (14, 18): {"N"}, (15, 18): {"N"}, (14, 19): {"N"}, (15, 19): {"N"},
    (14, 20): {"N"}, (15, 20): {"N"}, (14, 21): {"N"}, (15, 21): {"N"},
    (15, 10): {"N"}, (14, 11): {"N"}, (15, 11): {"N"}, 
    (20, 15) : {"N"},
    (3, 22): {"N"}, (23, 1) : {"N"}, (18, 2): {"N"},
    (23, 0): {"N"},

    # Vertical abajo (↓)
    (0, 2): {"S"}, (1, 2): {"S"}, (0, 3): {"S"}, (1, 3): {"S"}, 
    (0, 4): {"S"}, (1, 4): {"S"}, (0, 5): {"S"}, (1, 5): {"S"},
    (0, 6): {"S"}, (1, 6): {"S"}, (0, 7): {"S"}, (1, 7): {"S"},
    (0, 8): {"S"}, (0, 9): {"S"}, (1, 9): {"S"},
    (0, 10): {"S"}, (1, 10): {"S"}, (0, 11): {"S"}, (1, 11): {"S"},
    (0, 12): {"S"}, (1, 12): {"S"}, (0, 13): {"S"}, (1, 13): {"S"},
    (0, 14): {"S"}, (1, 14): {"S"}, (0, 15): {"S"}, (1, 15): {"S"},
    (0, 16): {"S"}, (1, 16): {"S"}, (0, 17): {"S"}, (1, 17): {"S"},
    (0, 18): {"S"}, (1, 18): {"S"}, (0, 19): {"S"}, (1, 19): {"S"},
    (0, 20): {"S"}, (1, 20): {"S"}, (0, 21): {"S"}, (1, 21): {"S"},
    (0, 22): {"S"}, (0, 23): {"S"}, (1, 23): {"S"},
    (6, 2): {"S"}, (7, 2): {"S"}, (6, 3): {"S"}, (7, 3): {"S"},
    (6, 4): {"S"}, (7, 4): {"S"}, (6, 5): {"S"}, (7, 5): {"S"},
    (6, 6): {"S"}, (7, 6): {"S"}, (6, 7): {"S"}, (7, 7): {"S"},
    (12, 3): {"S"}, (13, 3): {"S"},
    (12, 4): {"S"}, (13, 4): {"S"}, (12, 5): {"S"}, (13, 5): {"S"},
    (12, 6): {"S"}, (13, 6): {"S"}, (12, 7): {"S"}, (13, 7): {"S"},
    (12, 12): {"S"}, (13, 12): {"S"}, (12, 13): {"S"}, (13, 13): {"S"},
    (12, 14): {"S"}, (13, 14): {"S"}, (12, 15): {"S"}, (13, 15): {"S"},
    (12, 16): {"S"}, (13, 16): {"S"}, (12, 17): {"S"}, (13, 17): {"S"},
    (12, 18): {"S"}, (13, 18): {"S"}, (12, 19): {"S"}, (13, 19): {"S"},
    (12, 20): {"S"}, (13, 20): {"S"}, (12, 21): {"S"}, (13, 21): {"S"},
    (12, 9): {"S"}, (13, 8): {"S"}, (12, 10): {"S"},

     # Dobles
    (1, 22): {"E", "S"}, (1, 8): {"S", "W"}, (9, 1): {"E", "N"}, (12, 2): {"S", "E"}, (13, 2): {"S", "E"},
    (14, 1): {"E", "N"}, (15, 1): {"E", "N"}, (18, 1): {"E", "N"}, (19, 1): {"E", "N"}, 
    (18, 4): {"N", "W"}, (19, 4): {"N", "E"}, (18, 6): {"N", "W"}, (22, 1): {"E", "N"}, (12, 11): {"W", "S"},
    (12, 10): {"W", "S"}, (12, 8): {"S", "E"}, (13, 8): {"S", "E"}, (15, 8): {"E", "N"}, (15, 9): {"E", "N"},
    (22, 11): {"N", "W"}, (22, 10): {"N", "W"}, (22, 17): {"N", "W"}, (22, 16): {"N", "W"}, (2, 14): {"E", "W"},
}

# Diccionario para direcciones de entrada a los estacionamientos
direcciones_salida = {
    (2, 14): {"E"}, (3, 21): {"N"}, (3, 6): {"S"}, (4, 12): {"S"},  (4, 3): {"N"},
    (5, 17): {"E"}, (8, 15): {"W"}, (9, 2): {"S"},  (10, 19): {"S"}, (10, 12): {"S"},
    (10, 7): {"N"},  (17, 21): {"N"}, (17, 6): {"E"}, (17, 4): {"E"}, (20, 18): {"S"},
    (20, 15): {"N"}, (20, 4): {"W"},
}

# Diccionario para direcciones de salida de los estacionamientos
direcciones_entrada = {
    (2, 14): {"W"}, (3, 21): {"S"}, (3, 6): {"N"}, (4, 12): {"N"},  (4, 3): {"S"},
    (5, 17): {"W"}, (8, 15): {"E"}, (9, 2): {"N"},  (10, 19): {"N"}, (10, 12): {"N"},
    (10, 7): {"S"},  (17, 21): {"S"}, (17, 6): {"W"}, (17, 4): {"W"}, (20, 18): {"N"},
    (20, 15): {"S"}, (20, 4): {"E"},
}


def solicitar_estacionamiento(estacionamientos, tipo):
    """
    Solicita al usuario que seleccione un estacionamiento del diccionario proporcionado.
    
    Args:
        estacionamientos (dict): Diccionario con los estacionamientos disponibles {1: (x1, y1), 2: (x2, y2), ...}.
        tipo (str): Tipo de estacionamiento solicitado ("entrada" o "salida").
    
    Returns:
        tuple: Coordenadas seleccionadas del estacionamiento en forma (x, y).
    """
    print(f"Estacionamientos disponibles para {tipo}:")
    for num, coords in estacionamientos.items():
        print(f"{num}: {coords}")
    
    while True:
        try:
            seleccion = int(input(f"Selecciona el número del estacionamiento de {tipo}: "))
            if seleccion in estacionamientos:
                return estacionamientos[seleccion]
            else:
                print(f"Número inválido. Por favor selecciona un número válido de la lista.")
        except ValueError:
            print("Por favor, introduce un número válido.")


# Crear la aplicación Flask
app = Flask(__name__)

# Función de representación de los agentes
def agent_portrayal(agent):
    if agent is None:
        return

    portrayal = {}
    if agent.__class__.__name__ == "Building":
        portrayal["Shape"] = "rect"
        portrayal["Color"] = "blue"
        portrayal["Filled"] = "true"
        portrayal["Layer"] = 0
        portrayal["w"] = 1
        portrayal["h"] = 1
    elif agent.__class__.__name__ == "TrafficLight":
        portrayal["Shape"] = "rect"
        portrayal["Color"] = "green" if agent.state == "green" else "yellow" if agent.state == "yellow" else "red"
        portrayal["Filled"] = "true"
        portrayal["Layer"] = 0
        portrayal["w"] = 1
        portrayal["h"] = 1
    elif agent.__class__.__name__ == "ParkingLot":
        portrayal["Shape"] = "rect"
        portrayal["Color"] = "yellow"
        portrayal["Filled"] = "true"
        portrayal["Layer"] = 0
        portrayal["w"] = 1
        portrayal["h"] = 1
    elif agent.__class__.__name__ == "Roundabout":
        portrayal["Shape"] = "rect"
        portrayal["Color"] = "brown"
        portrayal["Filled"] = "true"
        portrayal["Layer"] = 0
        portrayal["w"] = 1
        portrayal["h"] = 1
    elif agent.__class__.__name__ == "Car":
        portrayal["Shape"] = "rect"
        portrayal["Color"] = "pink"
        portrayal["Filled"] = "true"
        portrayal["Layer"] = 0
        portrayal["w"] = 1
        portrayal["h"] = 1

    return portrayal


# Crear la cuadrícula de visualización
grid = CanvasGrid(agent_portrayal, 24, 24, 480, 480)

# Solicitar al usuario los estacionamientos de entrada y salida
entrada = solicitar_estacionamiento(estacionamientos, "entrada")
salida = solicitar_estacionamiento(estacionamientos, "salida")

# Configurar el servidor
server = ModularServer(
    CityModel,
    [grid],
    "City Traffic Simulation",
    {
        "width": 24,
        "height": 24,
        "estacionamientos": estacionamientos,
        "num_cars": 1,
        "entrada": entrada,
        "salida": salida,
        "street_directions": street_directions,
        "direcciones_entrada": direcciones_entrada,
        "direcciones_salida": direcciones_salida,
    },
)

server.port = 8200

if __name__ == '__main__':
    server.launch()
