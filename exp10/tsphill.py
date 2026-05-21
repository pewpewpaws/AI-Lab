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


def get_neighbors(route):
    neighbors = []
    
    # Loop through every position except the very last one
    for i in range(len(route)-1):
        for j in range(i+1, len(route)):
            new_route = route.copy()

            # Swap cities
            new_route[i], new_route[j] = new_route[j], new_route[i]

            neighbors.append(new_route)
    return neighbors

def hill_climbing(graph):
    n = len(graph)
    current_route = list(range(n))
    random.shuffle(current_route)
    current_cost = total_distance(current_route, graph)
    print("Initial Route :", current_route)
    print("Initial Distance :", current_cost)
    while True:
        neighbors = get_neighbors(current_route)
        best_route = current_route
        best_cost = current_cost
        for route in neighbors:
            cost = total_distance(route, graph)
            if cost < best_cost:
                best_cost = cost
                best_route = route
        if best_cost >= current_cost:
            break
        current_route = best_route
        current_cost = best_cost
        print("Better Route: ", current_route)
        print("Distance: ", current_cost)
    return current_route, current_cost

print("TSP using Hill Climbing")

n = int(input("Enter number of cities: "))

graph = []

print("Enter Distance Matrix:")

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)
best_route, shortest_distance = hill_climbing(graph)
best_route.append(best_route[0])
print("\nFinal Best Route :", best_route)
print("Shortest Distance :", shortest_distance)

