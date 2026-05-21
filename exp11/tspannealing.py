import math
import random

def total_distance(route, graph):
    # 1. Create a full loop that ends where it started
    full_loop = route + [route[0]]
    
    total = 0
    
    # 2. Look at each leg of the journey side-by-side
    for i in range(len(full_loop) - 1):
        current_stop = full_loop[i]
        next_stop = full_loop[i+1]
        
        # 3. Add the distance between these two stops
        total += graph[current_stop][next_stop]
        
    return total


def get_neighbor(route):
    new_route = route.copy()
    i = random.randint(0, len(route) - 1)
    j = random.randint(0, len(route) - 1)
    new_route[i], new_route[j] = new_route[j], new_route[i]
    return new_route

def simulated_annealing(graph):
    n = len(graph)
    current_route = list(range(n))
    random.shuffle(current_route)

    current_cost = total_distance(current_route, graph)
    best_route = current_route.copy()
    best_cost = current_cost

    temperature = 100
    cooling = 0.95

    print("Initial Route :", current_route)
    print("Initial Distance :", current_cost)

    while temperature > 1:
        new_route = get_neighbor(current_route)
        new_cost = total_distance(new_route, graph)
        diff = new_cost - current_cost
        if diff < 0 or random.random() < math.exp(-diff/temperature):
            current_route = new_route
            current_cost = new_cost

            if current_cost < best_cost:
                best_route = current_route.copy()
                best_cost = current_cost
                print("Better Route: ", best_route)
                print("Distance: ", best_cost)

        temperature *= cooling

    return best_route, best_cost

print("TSP using Simulated Annealing")

n = int(input("Enter number of cities: "))

graph = []

print("Enter Distance Matrix:")

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

best_route, shortest_distance = simulated_annealing(graph)

# Complete cycle
best_route.append(best_route[0])

print("\nFinal Best Route :", best_route)
print("Shortest Distance :", shortest_distance)