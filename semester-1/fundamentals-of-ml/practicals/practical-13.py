# Implementation of genetic algorithm
import random

# 1. Generate initial population
population = [random.randint(0, 31) for _ in range(6)]

# 2. Evaluate fitness
def fitness(x):
    return x * x

# 3. Select best individuals
for generation in range(5):
    population = sorted(
        population, key=fitness, reverse=True
    )
    
    print("Generation", generation)
    print(population)
    
    parent1 = population[0]
    parent2 = population[1]
    
    child = (parent1 + parent2) // 2
    
    if random.random() < 0.3:
        child += random.randint(-2, 2)
    
    population[-1] = child

print("Best solution:", population[0])

# 4. Perform corssover

# 5. Apply mutation

# 6. Repeat until termination
