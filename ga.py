import numpy as np
import random

# Шаг 1: Определение городов (координаты)
cities = np.array([
    [0, 0],    # Город 0
    [1, 0],    # Город 1
    [0, 1],    # Город 2
    [1, 1],    # Город 3
    [0.5, 0.5] # Город 4
])
num_cities = len(cities)

# Матрица расстояний
dist_matrix = np.zeros((num_cities, num_cities))
for i in range(num_cities):
    for j in range(num_cities):
        dist_matrix[i][j] = np.linalg.norm(cities[i] - cities[j])

# Параметры ГА
population_size = 50
num_generations = 200
mutation_rate = 0.05
elite_size = 2

# Функция длины маршрута
def tour_length(tour):
    length = 0
    for i in range(num_cities - 1):
        length += dist_matrix[tour[i]][tour[i+1]]
    length += dist_matrix[tour[-1]][tour[0]]  # Возврат
    return length

# Функция fitness (минимизируем длину, так что fitness = 1 / length)
def fitness(tour):
    return 1 / tour_length(tour)

# Инициализация популяции
def create_population():
    population = []
    for _ in range(population_size):
        tour = list(range(num_cities))
        random.shuffle(tour)
        population.append(tour)
    return population

# Селекция: Турнирная (k=3)
def tournament_selection(population, k=3):
    selected = random.sample(population, k)
    selected.sort(key=fitness, reverse=True)
    return selected[0]

# Кроссовер: Order Crossover (OX)
def order_crossover(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))
    child = [-1] * size
    child[start:end+1] = parent1[start:end+1]
    remaining = [gene for gene in parent2 if gene not in child]
    idx = 0
    for i in range(size):
        if child[i] == -1:
            child[i] = remaining[idx]
            idx += 1
    return child

# Мутация: Swap двух городов
def mutate(tour):
    if random.random() < mutation_rate:
        i, j = random.sample(range(num_cities), 2)
        tour[i], tour[j] = tour[j], tour[i]
    return tour

# Основной цикл ГА
population = create_population()

for generation in range(num_generations):
    # Оценка и сортировка
    population.sort(key=fitness, reverse=True)
    
    # Элитиизм
    new_population = population[:elite_size]
    
    # Создание новых особей
    while len(new_population) < population_size:
        parent1 = tournament_selection(population)
        parent2 = tournament_selection(population)
        child = order_crossover(parent1, parent2)
        child = mutate(child)
        new_population.append(child)
    
    population = new_population
    
    # Лучший в поколении
    best_tour = population[0]
    best_length = tour_length(best_tour)
    if generation % 50 == 0:
        print(f"Поколение {generation}: Лучшая длина = {best_length:.2f}")

# Финальный результат
best_tour = max(population, key=fitness)
best_length = tour_length(best_tour)
print(f"Лучший маршрут: {best_tour}")
print(f"Минимальная длина: {best_length:.2f}")