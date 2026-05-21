# Experiment 10: Travelling Salesman Problem using Hill Climbing

---

## Algorithm

```
Experiment 10: Travelling Salesman Problem using Hill Climbing
Objective: Implement and test Hill Climbing based search to solve the Travelling Salesman Problem.

Input: Number of cities, Distance matrix (cost between every pair of cities)
Output: Initial random route and its distance, Each improved route found during climbing, Final best route and shortest distance


1. Start.
2. Read the number of cities (n) and the n x n distance matrix from the user.
3. Define total_distance(route, graph):
   a. Append the starting city to the end of the route to form a complete cycle.
   b. Sum the distances between consecutive cities in the cycle and return the total.
4. Define get_neighbors(route):
   a. For every pair of distinct positions (i, j) in the route:
      - Swap the cities at positions i and j to create a new route.
      - Add the new route to the neighbors list.
   b. Return all neighbor routes.
5. Generate a random initial route (shuffle of cities 0 to n-1).
6. Compute the initial cost using total_distance.
7. Print the initial route and distance.
8. Repeat (Hill Climbing loop):
   a. Generate all neighbor routes using get_neighbors.
   b. Find the neighbor with the lowest total distance.
   c. If the best neighbor's cost is greater than or equal to the current cost, stop (local minimum reached).
   d. Otherwise, update the current route and cost to the best neighbor.
   e. Print the improved route and distance.
9. Append the starting city to the final route to show the complete cycle.
10. Print the final best route and shortest distance found.
11. Stop.
```

---

## Code

```python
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
```

---

## Output

```
TSP using Hill Climbing
Enter number of cities: 4
Enter Distance Matrix:
0 10 15 20
10 0 35 25
15 35 0 30
20 25 30 0
Initial Route : [2, 1, 0, 3]
Initial Distance : 95
Better Route:  [3, 1, 0, 2]
Distance:  80

Final Best Route : [3, 1, 0, 2, 3]
Shortest Distance : 80
```
