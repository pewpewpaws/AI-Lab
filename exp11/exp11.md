# Experiment 11: Travelling Salesman Problem using Simulated Annealing

---

## Algorithm

```
Experiment 11: Travelling Salesman Problem using Simulated Annealing
Objective: Implement the Simulated Annealing search algorithm to solve the Travelling Salesman Problem.

Input: Number of cities, Distance matrix (cost between every pair of cities)
Output: Initial random route and its distance, Each new best route found during annealing, Final best route and shortest distance


1. Start.
2. Read the number of cities (n) and the n x n distance matrix from the user.
3. Define total_distance(route, graph):
   a. Append the starting city to the end of the route to form a complete cycle.
   b. Sum the distances between consecutive cities in the cycle and return the total.
4. Define get_neighbor(route):
   a. Copy the current route.
   b. Pick two random positions i and j and swap the cities at those positions.
   c. Return the new route.
5. Generate a random initial route (shuffle of cities 0 to n-1).
6. Compute the initial cost. Set best_route = initial route, best_cost = initial cost.
7. Set temperature = 100, cooling_rate = 0.95.
8. Print the initial route and distance.
9. Repeat while temperature > 1 (Simulated Annealing loop):
   a. Generate a neighbor route using get_neighbor.
   b. Compute new_cost for the neighbor.
   c. Compute diff = new_cost - current_cost.
   d. Accept the neighbor if:
      - diff < 0 (it is a better route), OR
      - random() < exp(-diff / temperature) (probabilistic acceptance of worse routes).
   e. If accepted, update current_route and current_cost.
   f. If current_cost < best_cost, update best_route and best_cost and print the improvement.
   g. Decrease temperature: temperature = temperature * cooling_rate.
10. After the loop ends, return best_route and best_cost.
11. Append the starting city to best_route to show the complete cycle.
12. Print the final best route and shortest distance found.
13. Stop.
```

---

## Code

```python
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
```

---

## Output

```
TSP using Simulated Annealing
Enter number of cities: 4
Enter Distance Matrix:
0 10 15 20 
10 0 35 25
15 35 0 30
20 25 30 0
Initial Route : [1, 3, 0, 2]
Initial Distance : 95
Better Route:  [3, 1, 0, 2]
Distance:  80

Final Best Route : [3, 1, 0, 2, 3]
Shortest Distance : 80
```
