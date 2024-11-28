"""
Descripción: Definición de las clases de agentes utilizados en la simulación de una ciudad. 
Cada clase representa un tipo de agente específico, como edificios, estacionamientos y glorietas, 
que interactúan dentro del modelo de la ciudad.

Autores: 
Sandra Paulina Herrera Rebolledo  A01798452 
Fernanda Ponce Maciel  A01799293
Ian Alexei Martínez Armendáriz  A01753288
Lorena Abigail Solís de los Santos  A01746602
Andrea Doce Murillo  A01799931
Fecha de creación/modificación: 22/11/2024
"""

from mesa import Agent
from collections import deque
import random

class Building(Agent):
    def __init__(self, pos, model):
        super().__init__(pos, model)
        self.pos = pos

class ParkingLot(Agent):
    """Agente de estacionamiento."""
    def __init__(self, unique_id, model, lot_number):
        super().__init__(unique_id, model)
        self.lot_number = lot_number  # Número del estacionamiento

class Roundabout(Agent):
    def __init__(self, pos, model):
        super().__init__(pos, model)
        self.pos = pos

class TrafficLight(Agent):
    def __init__(self, pos, model, orientation):
        super().__init__(pos, model)
        self.orientation = orientation
        self.state = "green" if orientation == "vertical" else "red"
        self.timer = 0

    def step(self):
        self.timer += 1
        if self.orientation == "horizontal":
            if self.state == "red" and self.timer >= 13:
                self.state = "green"
                self.timer = 0
            elif self.state == "green" and self.timer >= 10:
                self.state = "yellow"
                self.timer = 0
            elif self.state == "yellow" and self.timer >= 3:
                self.state = "red"
                self.timer = 0
        elif self.orientation == "vertical":
            if self.state == "green" and self.timer >= 10:
                self.state = "yellow"
                self.timer = 0
            elif self.state == "yellow" and self.timer >= 3:
                self.state = "red"
                self.timer = 0
            elif self.state == "red" and self.timer >= 13:
                self.state = "green"
                self.timer = 0

class Car(Agent):
    """Agente que representa un carro, se mueve respetando las direcciones de las calles y los semáforos."""

    def __init__(self, unique_id, model, position, estacionamiento=None):
        super().__init__(unique_id, model)
        self.position = position  # Posición inicial del carro
        self.destination = None  # Destino del carro
        self.estacionamiento = estacionamiento  # Identificador del estacionamiento actual si el auto está en uno
        self.en_estacionamiento = True if estacionamiento else False  # Si comienza en un estacionamiento


    def set_destination(self, destination):
        """Establece el destino del carro."""
        if destination and isinstance(destination, tuple):
            self.destination = destination
            self.entrando = True  # Al establecer el destino, asumimos que el carro está entrando
            print(f"[INFO] Car {self.unique_id}: Destino establecido en {destination}")
        else:
            raise ValueError("La coordenada de destino no es válida.")

    def get_next_position_from_directions(self, allowed_directions):
        """Obtiene la siguiente posición basada en las direcciones permitidas."""
        if not allowed_directions:
            print(f"[WARN] Car {self.unique_id}: No hay direcciones permitidas desde {self.position}.")
            return None

        # Seleccionar una dirección del conjunto de direcciones
        direction = next(iter(allowed_directions))  # Aquí selecciona la primera dirección del conjunto

        # Obtener la siguiente posición basándose en la dirección
        x, y = self.position
        if direction == "N":  # Mover al norte
            return (x, y + 1)
        elif direction == "S":  # Mover al sur
            return (x, y - 1)
        elif direction == "E":  # Mover al este
            return (x + 1, y)
        elif direction == "W":  # Mover al oeste
            return (x - 1, y)

        return None
    
    def move_towards_destination(self):
        if not self.destination:
            print(f"[WARN] Car {self.unique_id}: No se ha establecido un destino.")
            return

        # Obtener las direcciones permitidas desde la posición actual
        allowed_directions = set()
        
        if self.en_estacionamiento:
            # El carro está saliendo del estacionamiento
            allowed_directions = self.model.direcciones_salida.get(self.position, set())
            print(f"[DEBUG] Car {self.unique_id}: Salida del estacionamiento desde {self.position} con direcciones -> {allowed_directions}")
            
            if allowed_directions:
                next_position = self.get_next_position_from_directions(allowed_directions)
                if next_position:
                    self.en_estacionamiento = False  # Una vez que tiene una dirección válida para moverse, ya no está en el estacionamiento
                    self.entrando = False
                    print(f"[INFO] Car {self.unique_id}: Ha salido del estacionamiento y ahora está en la calle.")
            else:
                print(f"[WARN] Car {self.unique_id}: No se encontró una dirección de salida desde el estacionamiento.")
                return

        if not self.en_estacionamiento:
            # El carro está en la calle
            allowed_directions = self.model.street_directions.get(self.position, set())
            print(f"[DEBUG] Car {self.unique_id}: En la calle desde {self.position} con direcciones -> {allowed_directions}")

        # Determinar la siguiente posición usando las direcciones obtenidas
        next_position = self.get_next_position_from_directions(allowed_directions)

        if next_position:
            # Verificar semáforo en la siguiente celda (si aplica)
            cell_content = self.model.grid.get_cell_list_contents(next_position)
            traffic_light = next((agent for agent in cell_content if isinstance(agent, TrafficLight)), None)
            if traffic_light and traffic_light.state == "red":
                print(f"[INFO] Car {self.unique_id}: Detenido en {self.position} por semáforo en rojo.")
                return

            # Mover el carro a la siguiente posición
            self.model.grid.move_agent(self, next_position)
            self.position = next_position
            print(f"[INFO] Car {self.unique_id}: Moviéndose a {self.position}.")
        else:
            print(f"[WARN] Car {self.unique_id}: No se encontró una posición válida para moverse.")


    def step(self):
        """Realiza un paso en la simulación."""
        if not self.destination:
            print(f"[WARN] Car {self.unique_id}: No se ha establecido un destino. Reestableciendo destino.")
            # Reestablecer el destino si no está presente
            self.set_destination(self.model.salida)

        if self.position != self.destination:
            self.move_towards_destination()


'''
def move_towards_destination(self):
        if not self.destination:
            print(f"[WARN] Car {self.unique_id}: No se ha establecido un destino.")
            return

        # Si el carro está saliendo del estacionamiento
        if self.entrando:
            # Obtener las direcciones permitidas desde la posición actual para la salida del estacionamiento
            allowed_directions = self.model.direcciones_salida.get(self.position, set())
            print(f"[DEBUG] Car {self.unique_id}: Salida del estacionamiento desde {self.position} con direcciones -> {allowed_directions}")

            # Determinar la siguiente posición usando las direcciones de salida
            next_position = self.get_next_position_from_directions(allowed_directions)

            # Si el auto ha llegado al destino del estacionamiento, cambiar a modo de calle
            if next_position == self.destination:
                print(f"[INFO] Car {self.unique_id}: Ha salido del estacionamiento y ahora está en la calle.")
                self.entrando = False  # Cambiar el estado a "en la calle"
                self.destination = None  # Ya no se requiere un destino fijo

        else:
            # Si el auto ya está en la calle, usar las direcciones del diccionario street_directions
            allowed_directions = self.model.street_directions.get(self.position, set())
            print(f"[DEBUG] Car {self.unique_id}: En la calle desde {self.position} con direcciones -> {allowed_directions}")

            # Determinar la siguiente posición usando las direcciones de las calles
            next_position = self.get_next_position_from_directions(allowed_directions)

        if next_position:
            # Verificar semáforo en la siguiente celda (si aplica)
            cell_content = self.model.grid.get_cell_list_contents(next_position)
            traffic_light = next((agent for agent in cell_content if isinstance(agent, TrafficLight)), None)
            if traffic_light and traffic_light.state == "red":
                print(f"[INFO] Car {self.unique_id}: Detenido en {self.position} por semáforo en rojo.")
                return

            # Mover el carro a la siguiente posición
            self.model.grid.move_agent(self, next_position)
            self.position = next_position
            print(f"[INFO] Car {self.unique_id}: Moviéndose a {self.position}.")
        else:
            print(f"[WARN] Car {self.unique_id}: No se encontró una posición válida para moverse.")

'''

'''
class Car(Agent):
    def __init__(self, unique_id, model, position):
        super().__init__(unique_id, model)
        self.position = position
        self.destination = None
        self.path = []

    def set_destination(self, destination):
        if destination and isinstance(destination, tuple):
            self.destination = destination
        else:
            raise ValueError("La coordenada de destino no es válida.")

    def bfs(self, start, goal):
        queue = deque([[start]])
        visited = set([start])

        while queue:
            path = queue.popleft()
            current = path[-1]
            if current == goal:
                return path

            neighbors = [
                (current[0] + 1, current[1]),
                (current[0] - 1, current[1]),
                (current[0], current[1] + 1),
                (current[0], current[1] - 1),
            ]

            for neighbor in neighbors:
                if (
                    0 <= neighbor[0] < self.model.grid.width
                    and 0 <= neighbor[1] < self.model.grid.height
                    and neighbor not in visited
                ):
                    cell_content = self.model.grid.get_cell_list_contents(neighbor)
                    if all(not isinstance(agent, Building) for agent in cell_content):
                        queue.append(path + [neighbor])
                        visited.add(neighbor)

        return []  # Si no hay camino, regresa lista vacía

    def move_towards_destination(self):
        if not self.path and self.position != self.destination:
            self.path = self.bfs(self.position, self.destination)

        if self.path and self.position != self.destination:
            next_position = self.path[0]
            cell_content = self.model.grid.get_cell_list_contents(next_position)

            # Verificar semáforo en la siguiente celda
            traffic_light = next(
                (agent for agent in cell_content if isinstance(agent, TrafficLight)), None
            )
            if traffic_light:
                if traffic_light.state == "red":
                    # No moverse si el semáforo está en rojo
                    return
                elif traffic_light.state in ("green", "yellow"):
                    # Avanzar si está en verde o amarillo
                    self.path.pop(0)
                    self.model.grid.move_agent(self, next_position)
                    self.position = next_position
            else:
                # Si no hay semáforo, moverse normalmente
                self.path.pop(0)
                self.model.grid.move_agent(self, next_position)
                self.position = next_position

        if self.position == self.destination:
            self.path = []  # Limpia la ruta al llegar

    def step(self):
        if self.position != self.destination:
            self.move_towards_destination()
'''

'''
from mesa import Agent
from collections import deque
import random

class Building(Agent):
    def __init__(self, pos, model):
        super().__init__(pos, model)
        self.pos = pos


class ParkingLot(Agent):
    def __init__(self, pos, model):
        super().__init__(pos, model)
        self.pos = pos


class Roundabout(Agent):
    def __init__(self, pos, model):
        super().__init__(pos, model)
        self.pos = pos


class TrafficLight(Agent):
    def __init__(self, pos, model, orientation):
        super().__init__(pos, model)
        self.orientation = orientation
        self.state = "green" if orientation == "vertical" else "red"
        self.timer = 0

    def step(self):
        """Changes the traffic light state based on a timer."""
        self.timer += 1
        if self.state == "red" and self.timer >= 10:
            self.state = "green"
            self.timer = 0
        elif self.state == "green" and self.timer >= 10:
            self.state = "red"
            self.timer = 0

class Car(Agent):
    def __init__(self, unique_id, model, position):
        """
        Initialize the car agent.
        :param unique_id: Unique identifier for the car.
        :param model: Reference to the model instance.
        :param position: Initial position of the car.
        """
        super().__init__(unique_id, model)
        self.position = position
        self.destination = None
        self.path = []

    def set_destination(self, destination):
        """Set the car's destination."""
        self.destination = destination

    def bfs(self, start, goal):
        """Find the shortest path to the goal using BFS."""
        queue = deque([[start]])
        visited = set([start])

        while queue:
            path = queue.popleft()
            current = path[-1]
        if current == goal:
            print(f"Path found for car {self.unique_id}: {path}")
            return path

        neighbors = [
            (current[0] + 1, current[1]),
            (current[0] - 1, current[1]),
            (current[0], current[1] + 1),
            (current[0], current[1] - 1),
        ]

        for neighbor in neighbors:
            if (
                0 <= neighbor[0] < self.model.grid.width
                and 0 <= neighbor[1] < self.model.grid.height
                and neighbor not in visited
            ):
                cell_content = self.model.grid.get_cell_list_contents(neighbor)
                # Permitir mover hacia estacionamientos y carreteras
                if any(isinstance(agent, (Road, ParkingLot)) for agent in cell_content):
                    queue.append(path + [neighbor])
                    visited.add(neighbor)

        print(f"No path found for car {self.unique_id} from {start} to {goal}.")
        return []


    def move_towards_destination(self):
        """Move the car towards its destination respecting road directions."""
        if not self.path:
            self.path = self.bfs(self.position, self.destination)
            print(f"Car {self.unique_id} generated path: {self.path}")

        if self.path and self.position != self.destination:
            next_position = self.path.pop(0)
            move_direction = (next_position[0] - self.position[0], next_position[1] - self.position[1])

            # Validar las direcciones permitidas en la celda actual
            cell_content = self.model.grid.get_cell_list_contents(self.position)
            is_valid_move = False
            for agent in cell_content:
                if isinstance(agent, Road) and move_direction in agent.directions:
                    is_valid_move = True
                    break

            if not is_valid_move:
                print(f"Car {self.unique_id} cannot move from {self.position} to {next_position}: Invalid direction.")
                return

            # Verificar semáforos en la celda destino
            cell_content_next = self.model.grid.get_cell_list_contents(next_position)
            for agent in cell_content_next:
                if isinstance(agent, TrafficLight) and agent.state != "green":
                    print(f"Car {self.unique_id} is waiting at traffic light at {next_position}.")
                    return

            # Mover el auto si la celda está libre
            if self.model.grid.is_cell_empty(next_position):
                self.model.grid.move_agent(self, next_position)
                self.position = next_position
                print(f"Car {self.unique_id} moved to {self.position}.")


    def step(self):
        """Perform a step in the simulation."""
        if self.position != self.destination:
            self.move_towards_destination()
        else:
            print(f"Car {self.unique_id} has reached its destination at {self.position}.")

            
    def move_towards_destination(self):
        """Move the car towards its destination."""
        if not self.path:
            self.path = self.bfs(self.position, self.destination)

        if self.path and self.position != self.destination:
            next_position = self.path.pop(0)
            cell_content = self.model.grid.get_cell_list_contents(next_position)


            # Check for traffic lights
            for agent in cell_content:
                if isinstance(agent, TrafficLight) and agent.state != "green":
                    return

            # Check if the next cell is empty
            if self.model.grid.is_cell_empty(next_position):
                self.model.grid.move_agent(self, next_position)
                self.position = next_position
'''

'''
class Obstacle(Agent):
    def __init__(self, pos, model):
        super().__init__(pos, model)


class Road(Agent):
    """Carretera con direcciones específicas."""
    def __init__(self, pos, model, directions):
        """
        :param directions: Lista de direcciones permitidas, e.g., [(1, 0), (-1, 0)]
        """
        super().__init__(pos, model)
        self.pos = pos
        self.directions = directions  # Lista de direcciones permitidas

'''