"""
Descripción: Este archivo define el modelo de la ciudad para la simulación. 
El modelo incluye la configuración de la cuadrícula, la activación aleatoria de los agentes, 
y la disposición inicial de los edificios, estacionamientos, glorietas y semáforos. 
Además, gestiona la creación y el comportamiento de los agentes, como los carros y los semáforos, 
dentro del entorno simulado.

Autores: 
Sandra Paulina Herrera Rebolledo  A01798452 
Fernanda Ponce Maciel  A01799293
Ian Alexei Martínez Armendáriz  A01753288
Lorena Abigail Solís de los Santos  A01746602
Andrea Doce Murillo  A01799931
Fecha de creación/modificación: 22/11/2024
"""


from mesa import Model
from mesa.time import RandomActivation
from mesa.space import MultiGrid
from agent import Car, TrafficLight, Building, ParkingLot, Roundabout

class CityModel(Model):
    def __init__(self, width, height, estacionamientos, num_cars, entrada, salida, street_directions, direcciones_entrada, direcciones_salida):
        super().__init__()
        self.grid = MultiGrid(width, height, torus=False)
        self.schedule = RandomActivation(self)
        estacionamientos = estacionamientos or {} 
        self.street_directions = street_directions 
        self.salida = salida 
        self.direcciones_entrada = direcciones_entrada
        self.direcciones_salida = direcciones_salida


        def place_agent(grid, agent, position): 
            """Coloca un agente en la posición dada, incluso si ya hay otros agentes en la celda."""
            grid.place_agent(agent, position)

        # Crear estacionamientos con números específicos
        for lot_number, (x, y) in estacionamientos.items():
            parking_lot = ParkingLot(unique_id=self.next_id(), model=self, lot_number=lot_number)
            place_agent(self.grid, parking_lot, (x, y))
            self.schedule.add(parking_lot)

        # Crear carros y colocarlos en posiciones iniciales válidas
        for i in range(num_cars):
            initial_position = (0, 0)  # Cambiar según tu mapa
            car = Car(unique_id=i + 1, model=self, position=initial_position)
            self.grid.place_agent(car, initial_position)
            self.schedule.add(car)
            car.set_destination(salida) 

        # Validar entrada y salida antes de usarlas
        if entrada is not None and 0 <= entrada[0] < self.grid.width and 0 <= entrada[1] < self.grid.height:
            car = Car(unique_id=1, model=self, position=entrada)
            place_agent(self.grid, car, entrada)
            self.schedule.add(car)
        else:
            print("Entrada no válida. No se colocará ningún coche.")

        if salida is not None and 0 <= salida[0] < self.grid.width and 0 <= salida[1] < self.grid.height:
            print(f"La salida está en la posición {salida}.")
        else:
            print("Salida no válida.")

     # Mapa: B = Edificio, SH = Semaforo Horizontal, SV = Semaforo Vertical, P = Estacionamiento , G = Glorieta
        map_layout = [
            ["", "", "", "", "", "", "", "", "SH", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], #1
            ["", "", "", "", "", "", "", "", "SH", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], #2
            ["", "", "B", "P", "B", "B", "SV", "SV", "B", "B", "B", "B", "", "", "", "", "B", "P", "B", "B", "B", "B", "", ""], #3
            ["", "", "B", "B", "B", "B", "", "", "B", "B", "B", "B", "", "", "", "", "B", "B", "B", "B", "B", "B", "", ""], #4
            ["", "", "B", "B", "B", "B", "", "", "B", "B", "P", "B", "", "", "", "", "B", "B", "B", "B", "B", "B", "", ""], #5
            ["", "", "B", "B", "B", "B", "", "", "SH", "", "", "", "", "", "", "", "B", "B", "B", "B", "P", "B", "", ""], #6
            ["", "", "B", "B", "B", "P", "", "", "SH", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], #7
            ["", "", "B", "B", "B", "B", "SV", "SV", "B", "B", "B", "B", "", "", "", "", "", "", "", "", "", "", "", ""], #8
            ["", "", "B", "B", "B", "B", "", "", "P", "B", "B", "B", "", "", "", "", "B", "B", "B", "B", "P", "B", "", ""], #9
            ["", "", "P", "B", "B", "B", "", "", "B", "B", "B", "B", "", "", "", "", "B", "B", "B", "B", "B", "B", "", ""], #10
            ["", "", "B", "B", "B", "B", "", "", "B", "B", "B", "B", "", "", "", "", "B", "B", "B", "B", "B", "B", "", ""], #11
            ["", "", "B", "B", "P", "B", "", "", "B", "B", "P", "B", "", "", "", "", "B", "B", "B", "B", "B", "B", "", ""], #12
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], #13
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "G", "G", "", "", "", "", "", "", "", "", ""], #14
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "G", "G", "", "", "SH", "", "", "", "", "", ""], #15
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "SH", "", "", "", "", "", ""], #16           
            ["", "", "B", "B", "B", "B", "", "", "B", "B", "P", "B", "", "", "", "", "B", "B", "SV", "SV", "B", "B", "", ""], #17
            ["SV", "SV", "B", "P", "B", "B", "", "", "B", "B", "B", "B", "", "", "", "", "B", "P", "", "", "B", "B", "", ""], #18
            ["", "", "SH", "", "", "", "", "", "", "", "", "", "", "", "", "", "B", "B", "", "", "B", "B", "", ""], #19
            ["", "", "SH", "", "", "", "", "", "", "", "", "", "", "", "", "", "B", "P", "", "", "P", "B", "", ""], #20
            ["", "", "B", "B", "P", "B", "", "", "B", "B", "B", "B", "", "", "", "", "B", "B", "", "", "B", "B", "", ""], #21
            ["", "", "B", "B", "B", "B", "SV", "SV", "B", "P", "B", "B", "", "", "", "", "B", "B", "", "", "B", "B", "", ""], #22
            ["", "", "", "", "", "SH", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], #23
            ["", "", "", "", "", "SH", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""], #24
        ]

        # Añadir agentes según el mapa
        for y, row in enumerate(reversed(map_layout)):
            for x, cell in enumerate(row):
                if cell == "B":
                    building = Building((x, y), self)
                    place_agent(self.grid, building, (x, y))
                elif cell == "SH":
                    traffic_light = TrafficLight((x, y), self, orientation="horizontal")
                    place_agent(self.grid, traffic_light, (x, y))
                    self.schedule.add(traffic_light)
                elif cell == "SV":
                    traffic_light = TrafficLight((x, y), self, orientation="vertical")
                    place_agent(self.grid, traffic_light, (x, y))
                    self.schedule.add(traffic_light)
                elif cell == "P":
                    # Encuentra el número del estacionamiento basado en las coordenadas
                    lot_number = next(
                        (num for num, coords in estacionamientos.items() if coords == (x, y)), 
                        None
                        )
                    if lot_number is not None:
                        parking_lot = ParkingLot(unique_id=self.next_id(), model=self, lot_number=lot_number)
                        place_agent(self.grid, parking_lot, (x, y))
                        self.schedule.add(parking_lot)
                elif cell == "G":
                    roundabout = Roundabout((x, y), self)
                    place_agent(self.grid, roundabout, (x, y))

        # Añadir autos
        for i in range(num_cars):
            if entrada is not None:
                car = Car(unique_id=i + 1, model=self, position=entrada)
                car.set_destination(salida)
                place_agent(self.grid, car, entrada)
                self.schedule.add(car)

    def step(self):
        print(f"Paso del modelo: {self.schedule.time}")
        self.schedule.step()

    def get_positions(self):
        """Genera una lista de diccionarios con la información de cada agente."""
        result = []
        for agent in self.schedule.agents:
            if hasattr(agent, 'pos'):  # Verifica que el agente tenga posición
                result.append({
                    "type": agent.__class__.__name__.lower(),  # Tipo del agente (car, person, etc.)
                    "position": {
                        "x": agent.pos[0],  # Coordenada X
                        "y": agent.pos[1],  # Coordenada Y
                        "z": 0              # Coordenada Z fija
                    },
                })
        return result  # Asegura que el return esté fuera del bucle


'''
from mesa import Model
from mesa.time import RandomActivation
from mesa.space import MultiGrid
from agent import Car, TrafficLight, Building, ParkingLot, Roundabout, Road

class CityModel(Model):
    def __init__(self, width, height, estacionamientos, num_cars, entrada, salida):
        super().__init__()
        self.grid = MultiGrid(width, height, torus=False)
        self.schedule = RandomActivation(self)

        def place_agent(grid, agent, position):
            """Coloca un agente en la posición dada."""
            grid.place_agent(agent, position)

        # Crear estacionamientos
        for (x, y) in estacionamientos:
            parking_lot = ParkingLot((x, y), self)
            place_agent(self.grid, parking_lot, (x, y))
            self.schedule.add(parking_lot)

        # Validar entrada y salida
        if entrada and self.is_valid_position(entrada):
            car = Car(unique_id=1, model=self, position=entrada)
            place_agent(self.grid, car, entrada)
            self.schedule.add(car)

        if salida and self.is_valid_position(salida):
            print(f"La salida está en la posición {salida}.")
        else:
            print("Salida no válida.")

        # Mapa
        map_layout = [
            ["<", "<", "<", "<", "<", "<", "<", "<", "SH", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<"], #1
            ["<", "<", "<", "<", "<", "<", "<", "<", "SH", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<"], #2
            ["v", "v", "B", "P", "B", "B", "SV", "SV", "B", "B", "B", "B", "v", "v", "^", "^", "B", "P", "B", "B", "B", "B", "^", "^"], #3
            ["v", "v", "B", "B", "B", "B", "^", "^", "B", "B", "B", "B", "v", "v", "^", "^", "B", "B", "B", "B", "B", "B", "^", "^"], #4
            ["v", "v", "B", "B", "B", "B", "^", "^", "B", "B", "P", "B", "v", "v", "^", "^", "B", "B", "B", "B", "B", "B", "^", "^"], #5
            ["v", "v", "B", "B", "B", "B", "^", "^", "SH", "<", "<", "<", "v", "v", "^", "^", "B", "B", "B", "B", "P", "B", "^", "^"], #6
            ["v", "v", "B", "B", "B", "P", "^", "^", "SH", "<", "<", "<", "v", "v", "^", "^", "<", "<", "<", "<", "<", "<", "^", "^"], #7
            ["v", "v", "B", "B", "B", "B", "SV", "SV", "B", "B", "B", "B", "v", "v", "^", "^", "<", "<", "<", "<", "<", "<", "^", "^"], #8
            ["v", "v", "B", "B", "B", "B", "^", "^", "P", "B", "B", "B", "v", "v", "^", "^", "B", "B", "B", "B", "P", "B", "^", "^"], #9
            ["v", "v", "P", "B", "B", "B", "^", "^", "B", "B", "B", "B", "v", "v", "^", "^", "B", "B", "B", "B", "B", "B", "^", "^"], #10
            ["v", "v", "B", "B", "B", "B", "^", "^", "B", "B", "B", "B", "v", "v", "^", "^", "B", "B", "B", "B", "B", "B", "^", "^"], #11
            ["v", "v", "B", "B", "P", "B", "^", "^", "B", "B", "P", "B", "v", "v", "^", "^", "B", "B", "B", "B", "B", "B", "^", "^"], #12
            ["v", "v", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "^", "^"], #13
            ["v", "v", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "<", "G", "G", "<", "<", "<", "<", "<", "<", "<", "^", "^"], #14
            ["v", "v", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", "G", "G", ">", ">", "SH", ">", ">", ">", ">", "^", "^"], #15
            ["v", "v", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", "SH", ">", ">", ">", ">","^", "^"], #16           
            ["v", "v", "B", "B", "B", "B", "v", "v", "B", "B", "P", "B", "v", "v", "^", "^", "B", "B", "SV", "SV", "B", "B", "^", "^"], #17
            ["SV", "SV", "B", "P", "B", "B", "v", "v", "B", "B", "B", "B", "v", "v", "^", "^", "B", "P", "^", "^", "B", "B","^", "^"], #18
            ["v", "v", "SH", "<", "<", "<", "v", "v", ">", ">", ">", ">", "v", "v", "^", "^", "B", "B", "^", "^", "B", "B", "^", "^"], #19
            ["v", "v", "SH", "<", "<", "<", "v", "v", ">", ">", ">", ">", "v", "v", "^", "^", "B", "P", "^", "^", "P", "B", "^", "^"], #20
            ["v", "v", "B", "B", "P", "B", "v", "v", "B", "B", "B", "B", "v", "v", "^", "^", "B", "B", "^", "^", "B", "B", "^", "^"], #21
            ["v", "v", "B", "B", "B", "B", "SV", "SV", "B", "P", "B", "B", "v", "v", "^", "^", "B", "B", "^", "^", "B", "B", "^", "^"], #22
            [">", ">", ">", ">", ">", "SH", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">"], #23
            [">", ">", ">", ">", ">", "SH", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">"], #24
        ]

        # Añadir agentes según el mapa
        for y, row in enumerate(reversed(map_layout)):
            for x, cell in enumerate(row):
                if cell == "B":
                    building = Building((x, y), self)
                    place_agent(self.grid, building, (x, y))
                elif cell == "SH":
                    traffic_light = TrafficLight((x, y), self, orientation="horizontal")
                    place_agent(self.grid, traffic_light, (x, y))
                    self.schedule.add(traffic_light)
                elif cell == "SV":
                    traffic_light = TrafficLight((x, y), self, orientation="vertical")
                    place_agent(self.grid, traffic_light, (x, y))
                    self.schedule.add(traffic_light)
                if cell == "P":
                    parking_lot = ParkingLot((x, y), self)
                    place_agent(self.grid, parking_lot, (x, y))
                    # Añadir una carretera al lado del estacionamiento
                    if x + 1 < self.grid.width and map_layout[y][x + 1] in ["<", ">", "^", "v"]:
                        road = Road((x + 1, y), self, directions=[(1, 0)])
                        self.grid.place_agent(road, (x + 1, y))
                    if x - 1 >= 0 and map_layout[y][x - 1] in ["<", ">", "^", "v"]:
                        road = Road((x - 1, y), self, directions=[(-1, 0)])
                        self.grid.place_agent(road, (x - 1, y))
                    if y + 1 < self.grid.height and map_layout[y + 1][x] in ["<", ">", "^", "v"]:
                        road = Road((x, y + 1), self, directions=[(0, 1)])
                        self.grid.place_agent(road, (x, y + 1))
                    if y - 1 >= 0 and map_layout[y - 1][x] in ["<", ">", "^", "v"]:
                        road = Road((x, y - 1), self, directions=[(0, -1)])
                        self.grid.place_agent(road, (x, y - 1))
                elif cell == "G":
                    roundabout = Roundabout((x, y), self)
                    place_agent(self.grid, roundabout, (x, y))

                elif cell == "<":
                    road = Road((x, y), self, directions=[(-1, 0)])  # Moverse a la izquierda
                    place_agent(self.grid, road, (x, y))
                elif cell == ">":
                    road = Road((x, y), self, directions=[(1, 0)])  # Moverse a la derecha
                    place_agent(self.grid, road, (x, y))
                elif cell == "^":
                    road = Road((x, y), self, directions=[(0, -1)])  # Moverse hacia arriba
                    place_agent(self.grid, road, (x, y))
                elif cell == "v":
                    road = Road((x, y), self, directions=[(0, 1)])  # Moverse hacia abajo
                    place_agent(self.grid, road, (x, y))


        # Añadir autos
        for i in range(num_cars):
            if entrada:
                car = Car(unique_id=i + 1, model=self, position=entrada)
                car.set_destination(salida)
                place_agent(self.grid, car, entrada)
                self.schedule.add(car)

    def is_valid_position(self, pos):
        """Verifica si una posición es válida dentro de la cuadrícula."""
        x, y = pos
        return 0 <= x < self.grid.width and 0 <= y < self.grid.height

    def step(self):
        """Avanza la simulación un paso."""
        print(f"Paso del modelo: {self.schedule.time}")
        self.schedule.step()

def get_positions(self):
    """Obtiene las posiciones de los agentes."""
    result = []
    for agent in self.schedule.agents:
        if hasattr(agent, 'pos'):  # Verifica que el agente tenga posición
            result.append({
                "type": agent.__class__.__name__.lower(),
                "position": {
                    "x": agent.pos[0],
                    "y": agent.pos[1],
                    "z": 0  # Coordenada Z fija
                },
            })
    return result  # Asegúrate de que está fuera del bucle


    def get_positions(self):
        """Obtiene las posiciones de los carros y el estado de los semáforos."""
        result = []
        for agent in self.schedule.agents:
            if isinstance(agent, Car):
                # Datos de los carros
                result.append({
                    "type": "car",
                    "position": {"x": agent.pos[0], "y": agent.pos[1]}
                })
            elif isinstance(agent, TrafficLight):
            # Datos de los semáforos
             result.append({
                 "type": "trafficlight",
                 "position": {"x": agent.pos[0], "y": agent.pos[1]},
                 "state": agent.state  # Estado: "green", "yellow", "red"
                 })
             return result
'''

