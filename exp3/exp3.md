# Experiment 3: 8-Puzzle Solver using A* Algorithm

---

## Algorithm

```
Experiment 3: 8-Puzzle Solver using A* Algorithm
Objective: Implement the A* algorithm to solve the 8-puzzle problem.

Input: Initial arrangement of the 8-puzzle board, Goal arrangement of the 8-puzzle board
Output: Number of moves required to reach the goal, Total number of states visited during the search


1. Start.
2. Read the initial state (9 numbers) and goal state (9 numbers) from the user.
3. Define the heuristic h(state): count the number of tiles that are not in their goal position (misplaced tiles).
4. Define the NEIGHBORS map: for each position 0–8, list the valid swap positions for the blank tile.
5. Compute h = heuristic(initial, goal), g = 0, f = g + h.
6. Initialize a min-heap (priority queue) with (f, g, initial_state) and an empty visited list.
7. Repeat while the priority queue is not empty:
   a. Pop the state with the lowest f value: (f, g, current_state).
   b. If current_state equals goal_state, return (g, visited_count) and stop.
   c. If current_state is already in visited, skip it.
   d. Mark current_state as visited.
   e. Find the index of the blank tile (0).
   f. For each neighbor index in NEIGHBORS[blank_index]:
      i.   Copy current_state and swap blank with the neighbor tile to form new_state.
      ii.  If new_state is not in visited:
           - new_g = g + 1
           - new_h = heuristic(new_state, goal)
           - new_f = new_g + new_h
           - Push (new_f, new_g, new_state) onto the priority queue.
8. If the queue is exhausted without finding the goal, return None (no solution).
9. Print the number of moves and total visited states.
10. Stop.
```

---

## Code

```python
import heapq
NEIGHBORS = {
   0: [1, 3],    1: [0, 2, 4],    2: [1, 5],
   3: [0, 4, 6], 4: [1, 3, 5, 7], 5: [2, 4, 8],
   6: [3, 7],    7: [4, 6, 8],    8: [5, 7]
}


def print_matrix(state):
   for i in range(0, 9, 3):
       print(state[i], state[i+1], state[i+2])

def heuristic(state, goal):
    count = 0
    for i in range(9):
        if(state[i] != goal[i]):
            count+=1
    return count

def astar(initial, goal):
    h = heuristic(initial, goal)
    g = 0
    f = g+h
    pq = [(f, g, initial)]
    visited = []
    while pq:
        f, g, curr = heapq.heappop(pq)
        if curr == goal:
            return g, len(visited)
        if curr in visited:
            continue
        visited.append(curr)

        zero_idx = curr.index(0)
        for nxt_idx in NEIGHBORS[zero_idx]:
            nxt_list = list(curr)
            nxt_list[zero_idx], nxt_list[nxt_idx] = nxt_list[nxt_idx], nxt_list[zero_idx]
            if nxt_list not in visited:
                new_g = g+1
                new_h = heuristic(nxt_list, goal)
                new_f = new_g + new_h
                heapq.heappush(pq, (new_f, new_g, nxt_list))
    return None   
start = list(map(int, input("Initial State: ").split()))
goal = list(map(int, input("Goal State: ").split()))

print("\n --- Initial Board ---")
print_matrix(start)
print("\n --- Goal Board ---")
print_matrix(goal)
print("Solving...")
result = astar(start, goal)

if result:
    moves, visited_state = result
    print(f"Solution found in {moves} moves")
    print(f"Visited States: {visited_state}")
else:
    print("No solution")
```

---

## Output

```
Initial State: 1 2 3 5 6 0 7 8 4
Goal State: 1 2 3 5 8 6 0 7 4

 --- Initial Board ---
1 2 3
5 6 0
7 8 4

 --- Goal Board ---
1 2 3
5 8 6
0 7 4
Solving...
Solution found in 3 moves
Visited States: 3
```
