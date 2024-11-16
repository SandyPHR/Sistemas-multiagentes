"""
Descripción: Este programa simula la limpieza de una habitación con múltiples agentes robots y celdas sucias.
Autores: 
Sandra Paulina Herrera Rebolledo  A01798452 
Fernanda Ponce Maciel  A01799293
Ian Alexei Martínez Armendáriz  A01753288
Lorena Abigail Solís de los Santos  A01746602
Andrea Doce Murillo  A01799931
Fecha de creación/modificación: 15/11/2024
"""

import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import colors
from collections import deque
from matplotlib.animation import FuncAnimation
from mesa import Agent, Model
from mesa.time import RandomActivation
from mesa.space import MultiGrid
from mesa.datacollection import DataCollector

# Coordenadas de edificios, estacionamientos, glorieta y semáforos
edificios = [
    (3, 3), (3, 5), (3, 6), 
    (4, 3), (4, 4), (4, 5), (4, 6),
    (5, 3), (5, 4), (5, 5), (5, 6), 
    (6, 3), (6, 4), (6, 5), (6, 6),
    (7, 3), (7, 4), (7, 5), 
    (8, 3), (8, 4), (8, 5), (8, 6),
    (9, 3), (9, 4), (9, 5), (9, 6), 
    (10, 4), (10, 5), (10, 6),
    (11, 3), (11, 4), (11, 5), (11, 6), 
    (12, 3), (12, 4), (12, 6),
    (17, 3), (17, 4), (17, 5), (17, 6), 
    (18, 3), (18, 5), (18, 6),
    (21, 3), (21, 4), (21, 6), 
    (22, 3), (22, 4), (22, 5), (22, 6),
    (3, 9), (3, 10), (3, 11), (3, 12),
    (4, 9), (4, 10), (4, 11), (4, 12), 
    (5, 9), (5, 10), (5, 12),
    (8, 9), (8, 10), (8, 11), (8, 12),
    (9, 10), (9, 11), (9, 12),
    (10, 9), (10, 10), (10, 11), (10, 12),
    (11, 9), (11, 10), (11, 11), (11, 12),
    (12, 9), (12, 10), (12, 12),
    (17, 9), (17, 10), (17, 12),
    (18, 9), (18, 10), (18, 11), (18,12),
    (21, 9), (21, 10), (21, 11), (21, 12),
    (22, 9), (22, 11), (22,12),
    (3, 17), (3, 19), (3, 20), (3, 21), (3, 22),
    (4, 17), (4, 18), (4, 19), (4, 20), (4, 21), (4, 22),
    (5, 17), (5, 18), (5, 19), (5, 20), (5, 21), (5, 22),
    (6, 17), (6, 18), (6, 19), (6, 20), (6, 22),
    (9, 17), (9, 18), (9, 19), (9, 20), (9, 22),
    (10, 17), (10, 18), (10, 19), (10, 20), (10, 21), (10, 22),
    (11, 17), (11, 18), (11, 19), (11, 20), (11, 21), (11, 22),
    (12, 17), (12, 18), (12, 19), (12, 20), (12, 21), (12, 22),
    (17, 17), (17, 18),
    (18, 17),
    (19, 17), (19, 18),
    (20, 17), 
    (21, 17), (21, 18),
    (22, 17), (22, 18),
    (17, 21), (17, 22),
    (18, 21), (18, 22),
    (19, 21), (19, 22),
    (20, 22), 
    (21, 21), (21, 22),
    (22, 21), (22, 22),
]

# Diccionario de estacionamientos con sus coordenadas y números
estacionamientos = {
    (10, 3): 1, (3, 4): 2, (18, 4): 3, (12, 5): 4, (21, 5): 5, (7, 6): 6,
    (9, 9): 7, (22, 10): 8, (5, 11): 9, (12, 11): 10, (17, 11): 11, (3, 18): 12,
    (18, 18): 13, (20, 18): 14, (6, 21): 15, (9, 21): 16, (20, 21): 17,
}

# Coordenadas de semáforos horizontales
semaforos_horizontales = [
    (18, 1), (18, 2), (3, 7), (3, 8), (8, 7), (8, 8), (22, 7), (22, 8), (17, 19), (17, 20)
]

# Coordenadas de semáforos verticales
semaforos_verticales = [
    (19, 3), (20, 3), (23, 6), (24, 6), (1, 9), (2, 9), (6, 9), (7, 9), (15, 18), (16, 18),
]

# Coordenadas de la glorieta
glorieta = [
    (14, 14), (15, 14), (14, 15), (15, 15),
]

# Función para encontrar celdas disponibles
def encontrar_celdas_disponibles(grid_size, ocupadas):
    """Encuentra celdas disponibles en la cuadrícula que no están ocupadas."""
    disponibles = []
    for x in range(grid_size):
        for y in range(grid_size):
            if (x, y) not in ocupadas:
                disponibles.append((x, y))
    return disponibles

# Definir el tamaño de la cuadrícula
grid_size = 25

# Crear la lista de celdas ocupadas
ocupadas = set(edificios + list(estacionamientos.keys()) + semaforos_horizontales + semaforos_verticales + glorieta)

# Encontrar celdas disponibles
disponibles = encontrar_celdas_disponibles(grid_size, ocupadas)

# Seleccionar 4 celdas aleatorias para los bloques rosas
bloques_rosas = random.sample(disponibles, 4)

# Función para dibujar la cuadrícula
def draw_grid(model, ax):
    """Dibuja la cuadrícula con los elementos del modelo."""
    grid_size = model.grid.width
    grid = np.zeros((grid_size, grid_size))

    # Agregar edificios, estacionamientos, glorieta y semáforos
    for coord in edificios:
        grid[coord] = 1
    for coord in estacionamientos:
        grid[coord] = 2
    for coord in glorieta:
        grid[coord] = 6

    for coord in semaforos_horizontales:
        grid[coord] = 3 if model.semaforo_color['horizontal'] == 0 else (4 if model.semaforo_color['horizontal'] == 1 else 5)
    for coord in semaforos_verticales:
        grid[coord] = 3 if model.semaforo_color['vertical'] == 0 else (4 if model.semaforo_color['vertical'] == 1 else 5)

    for coord in bloques_rosas:
        grid[coord] = 8

    for agent in model.schedule.agents:
        grid[agent.pos] = 7

    cmap = colors.ListedColormap([
        (1, 1, 1), (0, 0, 1), (1, 1, 0), 
        (0, 1, 0), (1, 1, 0), (1, 0, 0), 
        (0.5, 0, 0), (1, 0.5, 1), (1, 0.6, 0.8)
    ])
    bounds = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    norm = colors.BoundaryNorm(bounds, cmap.N)

    ax.clear()
    ax.imshow(grid, cmap=cmap, norm=norm)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(True, which='both', color='gray', linestyle='-', linewidth=0.5)

    # Agregar los números de los estacionamientos
    for (x, y), num in estacionamientos.items():
        ax.text(y, x, str(num), ha='center', va='center', fontsize=8, color='black', weight='bold')

# Clase para los carros
class Car(Agent):
    """Un carro que se mueve de un estacionamiento a otro."""
    def __init__(self, unique_id, model, start_pos):
        super().__init__(unique_id, model)
        self.pos = start_pos
        self.path = []

    def find_path(self, start_pos, end_pos):
        """Encuentra el camino más corto entre el inicio y el destino."""
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        visited = set()
        queue = deque([(start_pos, [])])

        while queue:
            (x, y), path = queue.popleft()

            if (x, y) == end_pos:
                return path

            for dx, dy in directions:
                new_x, new_y = x + dx, y + dy
                new_pos = (new_x, new_y)

                if new_pos not in visited and 0 <= new_x < self.model.grid.width and 0 <= new_y < self.model.grid.height:
                    if new_pos not in edificios and new_pos not in semaforos_horizontales and new_pos not in semaforos_verticales:
                        visited.add(new_pos)
                        queue.append((new_pos, path + [new_pos]))

        return []

    def move(self, target_pos):
        """El carro se mueve a lo largo de la ruta encontrada."""
        if not self.path:
            self.path = self.find_path(self.pos, target_pos)

        if self.path:
            self.pos = self.path.pop(0)

    def step(self):
        """El carro se mueve a su destino."""
        pass

# Modelo de la ciudad
class CityModel(Model):
    """El modelo de la ciudad con carros que se mueven entre estacionamientos."""
    def __init__(self, width, height, estacionamientos, num_cars):
        super().__init__()
        self.num_agents = num_cars
        self.grid = MultiGrid(width, height, True)
        self.schedule = RandomActivation(self)

        # Agregar los estacionamientos en el modelo
        self.estacionamientos = list(estacionamientos.keys())
        
        # Crear agentes (carros)
        for i in range(self.num_agents):
            start_pos = random.choice(self.estacionamientos)
            a = Car(i, self, start_pos)
            self.schedule.add(a)
            self.grid.place_agent(a, start_pos)

        # Recolector de datos
        self.datacollector = DataCollector(
            agent_reporters={"Pos": "pos"}
        )

        # Ciclo de semáforo
        self.semaforo_color = {'horizontal': 0, 'vertical': 2}
        self.semaforo_ciclo = ['green', 'yellow', 'red']
        self.semaforo_interval = 10

    def step(self):
        """Avanzar un paso en el modelo."""
        self.datacollector.collect(self)
        self.schedule.step()

        # Actualizar los semáforos
        self.semaforo_color['horizontal'] = (self.semaforo_color['horizontal'] + 1) % len(self.semaforo_ciclo)
        self.semaforo_color['vertical'] = (self.semaforo_color['vertical'] + 1) % len(self.semaforo_ciclo)

    def get_agent_data(self):
        """Recoger los datos de los agentes."""
        return self.datacollector.get_agent_vars_dataframe()

# Crear y correr el modelo
num_cars = 1
model = CityModel(grid_size, grid_size, estacionamientos, num_cars)

# Ingreso del usuario para el movimiento del carro
starting_parking = int(input("Ingresa el número del estacionamiento donde está el carro: "))
destination_parking = int(input("Ingresa el número del estacionamiento al que quiere ir el carro: "))

starting_pos = [pos for pos, num in estacionamientos.items() if num == starting_parking][0]
destination_pos = [pos for pos, num in estacionamientos.items() if num == destination_parking][0]

agent = model.schedule.agents[0]
agent.pos = starting_pos

def animate(i):
    """Función de animación para actualizar la posición del carro y redibujar la cuadrícula."""
    agent.move(destination_pos)
    draw_grid(model, ax)
    model.step()

fig, ax = plt.subplots(figsize=(8, 8))
ani = FuncAnimation(fig, animate, frames=100, interval=500)
plt.show()

# Función para dibujar el grid
def draw_grid(model, ax):
    """Dibuja la cuadrícula con los elementos del modelo."""
    grid_size = model.grid.width
    grid = np.zeros((grid_size, grid_size))

    # Agregar edificios, estacionamientos, glorieta y semáforos
    for coord in edificios:
        grid[coord] = 1
    for coord in estacionamientos:
        grid[coord] = 2
    for coord in glorieta:
        grid[coord] = 6

    for coord in semaforos_horizontales:
        grid[coord] = 3 if model.semaforo_color['horizontal'] == 0 else (4 if model.semaforo_color['horizontal'] == 1 else 5)
    for coord in semaforos_verticales:
        grid[coord] = 3 if model.semaforo_color['vertical'] == 0 else (4 if model.semaforo_color['vertical'] == 1 else 5)

    for coord in bloques_rosas:
        grid[coord] = 8

    for agent in model.schedule.agents:
        grid[agent.pos] = 7

    cmap = colors.ListedColormap([
        (1, 1, 1), (0, 0, 1), (1, 1, 0), 
        (0, 1, 0), (1, 1, 0), (1, 0, 0), 
        (0.5, 0, 0), (1, 0.5, 1), (1, 0.6, 0.8)
    ])
    bounds = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    norm = colors.BoundaryNorm(bounds, cmap.N)

    ax.clear()
    ax.imshow(grid, cmap=cmap, norm=norm)
    ax.set_xticks([])
    ax.set_yticks([])

    # Añadir los números de los estacionamientos
    for coord, num in estacionamientos.items():
        ax.text(coord[1], coord[0], str(num), ha='center', va='center', color='black', fontsize=10)
