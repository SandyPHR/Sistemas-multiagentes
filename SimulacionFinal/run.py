"""
Descripción: Archivo se encarga de iniciar el servidor para la simulación de la ciudad. .
Autores: 
Sandra Paulina Herrera Rebolledo  A01798452 
Fernanda Ponce Maciel  A01799293
Ian Alexei Martínez Armendáriz  A01753288
Lorena Abigail Solís de los Santos  A01746602
Andrea Doce Murillo  A01799931
Fecha de creación/modificación: 15/11/2024
"""

from flask import Flask, jsonify
from mesa.visualization.modules import CanvasGrid
from mesa.visualization.ModularVisualization import ModularServer
from model import CityModel
from agent import ParkingLot
import threading
import time

# Crear el modelo compartido
city_model = CityModel(
    width=24,
    height=24,
    estacionamientos=[],  # Lista inicial de estacionamientos
    num_cars=1,
    entrada=(3, 6),
    salida=(8, 15)
)

# Configuración del servidor Flask
app = Flask(__name__)


@app.route('/datos', methods=['GET'])
def get_positions():
    """
    Endpoint para obtener los datos actualizados de los agentes en Mesa.
    """
    agent_positions = [
        {
            "type": agent.__class__.__name__.lower(),
            "position": {"x": agent.position[0], "y": agent.position[1], "z": 0},
            "id": agent.unique_id,
            "path": agent.path if hasattr(agent, "path") else None
        }
        for agent in city_model.schedule.agents
        if hasattr(agent, "position")
    ]
    return jsonify(agent_positions)


def run_mesa():
    """
    Hilo que ejecuta la simulación de Mesa.
    """
    while True:
        city_model.step()
        time.sleep(5)  # Controla la velocidad de los pasos en la simulación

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
        portrayal["w"] = 0.9
        portrayal["h"] = 0.9
    elif agent.__class__.__name__ == "TrafficLight":
        portrayal["Shape"] = "rect"
        portrayal["Color"] = "green" if agent.state == "green" else "yellow" if agent.state == "yellow" else "red"
        portrayal["Filled"] = "true"
        portrayal["Layer"] = 0
        portrayal["w"] = 0.9
        portrayal["h"] = 0.9
    elif agent.__class__.__name__ == "ParkingLot":
        portrayal["Shape"] = "rect"
        portrayal["Color"] = "yellow"
        portrayal["Filled"] = "true"
        portrayal["Layer"] = 0
        portrayal["w"] = 0.9
        portrayal["h"] = 0.9
    elif agent.__class__.__name__ == "Roundabout":
        portrayal["Shape"] = "rect"
        portrayal["Color"] = "brown"
        portrayal["Filled"] = "true"
        portrayal["Layer"] = 0
        portrayal["w"] = 0.9
        portrayal["h"] = 0.9
    elif agent.__class__.__name__ == "Car":
        portrayal["Shape"] = "rect"
        portrayal["Color"] = "pink"
        portrayal["Filled"] = "true"
        portrayal["Layer"] = 0
        portrayal["w"] = 0.9
        portrayal["h"] = 0.9

    return portrayal


# Crear la cuadrícula de visualización para Mesa
grid = CanvasGrid(agent_portrayal, 24, 24, 500, 500)

# Configurar el servidor Modular de Mesa
mesa_server = ModularServer(
    CityModel,
    [grid],
    "City Traffic Simulation",
    {
        "width": 24,
        "height": 24,
        "estacionamientos": [],
        "num_cars": 1,
        "entrada": (3, 6),
        "salida": (8, 15),
    },
)
mesa_server.port = 8200


def run_mesa_server():
    """
    Hilo que ejecuta el servidor de visualización de Mesa.
    """
    mesa_server.launch()


if __name__ == "__main__":
    # Crear hilos para Mesa y Flask
    threading.Thread(target=run_mesa, daemon=True).start()
    threading.Thread(target=run_mesa_server, daemon=True).start()

    # Iniciar el servidor Flask
    print("Iniciando servidor Flask con Mesa...")
    app.run(host="0.0.0.0", port=5100, debug=True)