# Experiment 1: 8-Puzzle Solver using BFS

---

## Algorithm

```
Experiment 1: 8-Puzzle Solver using BFS
Objective: Solve the 8-puzzle problem using the Breadth First Search technique.

Input: Initial arrangement of the 8-puzzle board, Goal arrangement of the 8-puzzle board
Output: Number of moves required to reach the goal, Total number of states visited during the search


1. Start.
2. Read the initial state (9 numbers) and goal state (9 numbers) from the user.
3. Define the NEIGHBORS map: for each position 0–8, list the positions the blank (0) can legally swap with.
4. Create a queue containing [initial_state, moves=0] and an empty visited list.
5. Repeat while the queue is not empty:
   a. Dequeue the front element (current_state, moves).
   b. If current_state is in visited, skip it.
   c. Mark current_state as visited.
   d. If current_state equals the goal_state, return (moves, visited_count) and stop.
   e. Find the index of the blank tile (0) in current_state.
   f. For each neighbor index in NEIGHBORS[blank_index]:
      i.  Copy current_state into a new list.
      ii. Swap blank with the neighbor tile.
      iii.If the new state is not already visited, enqueue it with moves + 1.
6. If the queue is exhausted without finding the goal, return None (no solution).
7. Print the number of moves and total visited states.
8. Stop.
```

---

## Code

```python
NEIGHBORS = {
   0: [1, 3],    1: [0, 2, 4],    2: [1, 5],
   3: [0, 4, 6], 4: [1, 3, 5, 7], 5: [2, 4, 8],
   6: [3, 7],    7: [4, 6, 8],    8: [5, 7]
}


def print_matrix(state):
   for i in range(0, 9, 3):
       print(state[i], state[i+1], state[i+2])


def solve_bfs(start, goal):
   queue = [[start, 0]]
   visited = []
  
   while queue:
       curr, moves = queue.pop(0)
      
       if curr in visited:
           continue
       visited.append(curr)
       if curr == goal:
           return moves, len(visited)
      
       zero_idx = curr.index(0)
      
       for nxt_idx in NEIGHBORS[zero_idx]:
           nxt_list = list(curr)
           nxt_list[zero_idx], nxt_list[nxt_idx] = nxt_list[nxt_idx], nxt_list[zero_idx]
          
           if nxt_list not in visited:
               queue.append([nxt_list, moves + 1])
              
   return None




init_state = list(map(int, input("Initial State: ").split()))
goal_state = list(map(int, input("Goal State:    ").split()))

print("\n--- Initial Board ---")
print_matrix(init_state)


print("\n--- Goal Board ---")
print_matrix(goal_state)


print("\nSearching...")
result = solve_bfs(init_state, goal_state)


if result:
   moves, visited_count = result
   print(f"\nSuccess! Solved in {moves} moves.")
   print(f"Total visited states: {visited_count}")
else:
   print("\nNo solution found.")
```

---

## Output

```
Initial State: 1 2 3 5 6 0 7 8 4
Goal State:    1 2 3 5 8 6 0 7 4

--- Initial Board ---
1 2 3
5 6 0
7 8 4

--- Goal Board ---
1 2 3
5 8 6
0 7 4

Searching...

Success! Solved in 3 moves.
Total visited states: 16
```
