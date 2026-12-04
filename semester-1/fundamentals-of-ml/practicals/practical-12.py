# Implementation of Hidden Markov Model / Markov Chain Simulation

import random

# 1. Define the states
states = ["Sunny", "Rainny"]

# 2. Create transition probability matrix
transition = {
    "Sunny": {"Sunny": 0.8, "Rainy": 0.2},
    "Rainy": {"Sunny": 0.4, "Rainy": 0.6},
}

# 3. Select initial state
current = "Sunny"

# 4. Generate next state using probabilities
print("Weather Simulation:")

# 5. Repeat for desired number of steps
for i in range(10):
    print(current)
    current = random.choices(
        list(transition[current].keys()),
        list(transition[current].values()),
    )[0]
