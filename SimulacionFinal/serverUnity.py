from flask import Flask, jsonify
from model import CityModel
from agent import ParkingLot
from server import estacionamientos, street_directions, direcciones_entrada, direcciones_salida, entrada, salida  # Importar parámetros del servidor

app = Flask(__name__)

# Establecer el número de carros manualmente
num_cars = 1

# Instancia del modelo con las direcciones y estacionamientos definidos en server.py
city_model = CityModel(
    width=24, 
    height=24, 
    estacionamientos=estacionamientos, 
    num_cars=num_cars, 
    entrada=entrada, 
    salida=salida, 
    street_directions=street_directions,
    direcciones_entrada=direcciones_entrada,
    direcciones_salida=direcciones_salida
)

@app.route("/datos", methods=["GET"])
def obtener_datos():
    # Avanza el modelo y devuelve los datos
    city_model.step()
    datos = []
    for agent in city_model.schedule.agents:
        if agent.__class__.__name__ == "Car":
            datos.append({
                "type": "car",
                "position": {
                    "x": agent.pos[0],
                    "y": agent.pos[1]
                }
            })
        elif agent.__class__.__name__ == "TrafficLight":
            datos.append({
                "type": "traffic_light",
                "position": {
                    "x": agent.pos[0],
                    "y": agent.pos[1]
                },
                "state": agent.state,
                "timer": agent.timer
            })
    return jsonify(datos)

if __name__ == "__main__":
    print("Iniciando servidor Flask para Unity...")
    app.run(host="0.0.0.0", port=5100, debug=True)
