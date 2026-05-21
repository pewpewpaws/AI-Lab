# Experiment 1: 8-Puzzle Solver using BFS
## Algorithm
---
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
---

```python
# Valid swap positions for the blank tile at each grid index
NEIGHBORS = {
   0: [1, 3],    1: [0, 2, 4],    2: [1, 5],
   3: [0, 4, 6], 4: [1, 3, 5, 7], 5: [2, 4, 8],
   6: [3, 7],    7: [4, 6, 8],    8: [5, 7]
}


# Print the flat 9-element state as a 3x3 grid
def print_matrix(state):
   for i in range(0, 9, 3):
       print(state[i], state[i+1], state[i+2])


# BFS: explores states level by level, guarantees minimum moves
def solve_bfs(start, goal):
   # Queue entries: [state, move_count]
   queue = [[start, 0]]
   visited = []
  
   while queue:
       curr, moves = queue.pop(0)
      
       # Skip already-explored states
       if curr in visited:
           continue
       visited.append(curr)
       if curr == goal:
           return moves, len(visited)
      
       # Find blank tile position
       zero_idx = curr.index(0)
      
       # Try every valid blank swap
       for nxt_idx in NEIGHBORS[zero_idx]:
           nxt_list = list(curr)
           # Swap blank with neighbour tile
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



# Experiment 2: Water Jug Problem using DFS

---

## Algorithm

```
Experiment 2: Water Jug Problem using DFS
Objective: Solve the Water Jug problem using the Depth First Search technique.

Input: Capacity of Jug A, Capacity of Jug B, Desired goal amount of water
Output: Sequence of jug states from the initial empty state to the goal state


1. Start.
2. Read the capacity of Jug A (jugA), capacity of Jug B (jugB), and the goal amount (D) from the user.
3. Initialize a stack with the state [0, 0] (both jugs empty) and an empty visited list.
4. Repeat while the stack is not empty:
   a. Pop the top state (x, y) from the stack.
   b. If (x, y) is already in visited, skip it.
   c. Mark (x, y) as visited and record it in the path string.
   d. If x == D or y == D, return the path string with "Goal Reached" and stop.
   e. Generate all possible next states and push them onto the stack:
      i.   Fill Jug A: push (jugA, y).
      ii.  Fill Jug B: push (x, jugB).
      iii. Empty Jug A: push (0, y).
      iv.  Empty Jug B: push (x, 0).
      v.   Pour from A to B: t = min(jugB - y, x); push (x - t, y + t).
      vi.  Pour from B to A: t = min(jugA - x, y); push (x + t, y - t).
5. If the stack is exhausted without reaching the goal, return "No solution".
6. Print the sequence of states leading to the goal.
7. Stop.
```

---

## Code

```python
# DFS solution for water jug problem
def waterjug(jugA,jugB,D):
    # Start: both jugs empty
    stack = [[0,0]]
    visited = []
    s = ""
    while stack:
        x,y = stack.pop()
        # Skip already-seen states
        if([x, y] in visited):
            continue
        visited.append([x,y])
        # Record path as string
        s+=f"({x}, {y}) -> "
        # Goal: either jug has exactly D litres
        if x == D or y == D:
            return s + "Goal Reached"
        
        # Fill jugA
        stack.append([jugA,y])
        # Fill jugB
        stack.append([x, jugB])
        # Empty jugA
        stack.append([0, y])
        # Empty jugB
        stack.append([x, 0])

        # Pour from jugA to jugB
        # Pour A→B: limited by space in B or water in A
        t = min(jugB-y, x)
        stack.append([x-t, y+t])

        # Pour from jugB to jugA
        # Pour B→A: limited by space in A or water in B
        t = min(jugA-x, y)
        stack.append([x+t, y-t])
    return "No solution"

jugA = int(input("Enter capacity of Jug A: "))
jugB = int(input("Enter capacity of Jug B: "))
goal_capacity = int(input("Enter goal capacity: "))

result = waterjug(jugA, jugB, goal_capacity)
print(result)
```

---

## Output

```
Enter capacity of Jug A: 4 
Enter capacity of Jug B: 3
Enter goal capacity: 2
(0, 0) -> (0, 3) -> (3, 0) -> (3, 3) -> (4, 2) -> Goal Reached
```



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
# Valid blank-tile swap positions for each grid index
NEIGHBORS = {
   0: [1, 3],    1: [0, 2, 4],    2: [1, 5],
   3: [0, 4, 6], 4: [1, 3, 5, 7], 5: [2, 4, 8],
   6: [3, 7],    7: [4, 6, 8],    8: [5, 7]
}


def print_matrix(state):
   for i in range(0, 9, 3):
       print(state[i], state[i+1], state[i+2])

# Misplaced-tiles heuristic: count tiles not in goal position
def heuristic(state, goal):
    count = 0
    for i in range(9):
        if(state[i] != goal[i]):
            count+=1
    return count

# A*: expands lowest f=g+h state first
def astar(initial, goal):
    h = heuristic(initial, goal)
    g = 0
    f = g+h
    # Min-heap entries: (f, g, state)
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
                # Each move costs 1
                new_g = g+1
                # Re-evaluate heuristic for new state
                new_h = heuristic(nxt_list, goal)
                new_f = new_g + new_h
                # Add to priority queue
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



# Experiment 4: Missionaries and Cannibals using A* Algorithm

---

## Algorithm

```
Experiment 4: Missionaries and Cannibals using A* Algorithm
Objective: Implement the A* algorithm to solve the Missionaries and Cannibals problem.

Input: Number of missionaries, Number of cannibals
Output: Number of moves to transport everyone, Total states visited, Step-by-step state of missionaries, cannibals, and boat at each move


1. Start.
2. Read the number of missionaries (mcount) and cannibals (ccount) from the user.
3. Define the validity check isvalid(m, c):
   a. Return False if m or c is out of range [0, 3].
   b. Return False if missionaries on the left bank are present but outnumbered by cannibals (m > 0 and m < c).
   c. Return False if missionaries on the right bank are present but outnumbered (3-m > 0 and 3-m < 3-c).
   d. Otherwise return True.
4. Define heuristic h(state) = m + c (total people remaining on the left bank).
5. Set start = (mcount, ccount, 1) and goal = (0, 0, 0).
   (State: missionaries on left, cannibals on left, boat side — 1=left, 0=right.)
6. Compute h = heuristic(start), g = 0, f = g + h.
7. Initialize a min-heap with (f, g, start, path=[start]) and an empty visited list.
8. Repeat while the priority queue is not empty:
   a. Pop the state with the lowest f: (f, g, current, path).
   b. If current == goal, return (g, visited_count, path) and stop.
   c. If current is in visited, skip it.
   d. Mark current as visited.
   e. Generate neighbors using moves: (0,1), (0,2), (2,0), (1,0), (1,1).
      - If boat is on the left (boat=1): subtract move from (m, c), set boat=0.
      - If boat is on the right (boat=0): add move to (m, c), set boat=1.
      - Only keep neighbors that pass isvalid.
   f. For each valid neighbor not in visited:
      - new_g = g + 1, new_h = heuristic(neighbor), new_f = new_g + new_h.
      - Push (new_f, new_g, neighbor, path + [neighbor]).
9. If no solution is found, return None.
10. Print the number of moves, visited states, and the full path of states.
11. Stop.
```

---

## Code

```python
import heapq

# Check no group of missionaries is outnumbered on either bank
def isvalid(m, c):
    # Bounds check
    if m < 0 or c < 0 or m > 3 or c > 3: return False
    # Left bank: missionaries outnumbered
    if m > 0 and m < c: return False
    # Right bank: missionaries outnumbered
    if 3-m > 0 and 3-m < 3-c: return False
    return True

# h = people remaining on left bank (to be transported)
def heuristic(state):
    m,c, boat = state
    return m+c

def get_neighbors(state):
    m,c,boat = state
    neighbors = []
    # Possible boat loads: (missionaries, cannibals)
    moves = [
        (0,1), (0,2),
        (2,0), (1,0),
        (1,1)
    ]
    for m_move, c_move in moves:
        # Boat on left → send people right
        if boat == 1:
            new_m, new_c = m-m_move, c-c_move
            # Boat moves to right
            new_boat = 0
        else:
            new_m, new_c = m+m_move, c+c_move
            # Boat moves back left
            new_boat = 1
        if isvalid(new_m, new_c):
            neighbors.append((new_m, new_c, new_boat))
    return neighbors

def astar(mcount, ccount):
    # State: (M_left, C_left, boat_side); 1=left, 0=right
    start = (mcount,ccount,1)
    goal = (0,0,0)
    h = heuristic(start)
    g = 0
    f = g+h
    # Track full path alongside state
    pq = [(f, g, start, [start])]
    visited = []
    while pq:
        f, g, curr, path = heapq.heappop(pq)
        if curr == goal:
            return g, len(visited), path
        if curr in visited:
            continue
        visited.append(curr)

        for neighbor in get_neighbors(curr):
            if neighbor not in visited:
                new_g = g + 1
                new_h = heuristic(neighbor)
                new_f = new_g + new_h
                heapq.heappush(pq, (new_f, new_g, neighbor, path + [neighbor]))
    return None

mcount = int(input("Enter number of missionaries: "))
ccount = int(input("Enter number of cannibals: "))
result = astar(mcount, ccount)
if result:
    moves, visited_state, path = result
    print(f"Solution Found in {moves} moves")
    print(f"Visted States: {visited_state}")
    for step in path:
        bank = "Left" if step[2] == 1 else "Right"
        print(f"Missionaries: {step[0]}, Cannibals: {step[1]}, Boat: {bank}")
else:
    print("No solution")
```

---

## Output

```
Enter number of missionaries: 3 
Enter number of cannibals: 3
Solution Found in 11 moves
Visted States: 13
Missionaries: 3, Cannibals: 3, Boat: Left
Missionaries: 2, Cannibals: 2, Boat: Right
Missionaries: 3, Cannibals: 2, Boat: Left
Missionaries: 3, Cannibals: 0, Boat: Right
Missionaries: 3, Cannibals: 1, Boat: Left
Missionaries: 1, Cannibals: 1, Boat: Right
Missionaries: 2, Cannibals: 2, Boat: Left
Missionaries: 0, Cannibals: 2, Boat: Right
Missionaries: 0, Cannibals: 3, Boat: Left
Missionaries: 0, Cannibals: 1, Boat: Right
Missionaries: 0, Cannibals: 2, Boat: Left
Missionaries: 0, Cannibals: 0, Boat: Right
```



# Experiment 5: Blocks World Domain using Best-First Search

---

## Algorithm

```
Experiment 5: Blocks World Domain using Best-First Search
Objective: Solve the Blocks World problem using Best-First Search with three different heuristic functions and compare results.

Input: Initial configuration of blocks across 3 stacks, Goal configuration of blocks across 3 stacks
Output: Number of states visited by each of the three heuristics (h1, h2, h3), Name of the best-performing heuristic


Heuristic Functions:
  h1 — Misplaced blocks: count blocks not in their correct goal position within each stack.
  h2 — Wrong stack: count blocks not in their goal stack (regardless of position within stack).
  h3 — Weighted: add 2 for each block in the wrong stack, 1 for each block in the right stack but wrong position.

Algorithm (run once for each heuristic):
1. Start.
2. Read the initial configuration of 3 stacks and the goal configuration of 3 stacks from the user.
3. Compute h = heuristic(initial, goal).
4. Initialize a min-heap (priority queue) with (h, initial_state) and an empty visited list.
5. Repeat while the priority queue is not empty:
   a. Pop the state with the lowest h value: (h, current_state).
   b. If current_state is in visited, skip it.
   c. Mark current_state as visited.
   d. If current_state == goal_state, return visited_count and stop.
   e. For each stack i (0–2) that is non-empty:
      For each other stack j (0–2, j != i):
        i.  Deep-copy current_state.
        ii. Pop the top block from stack i and push it onto stack j.
        iii.If new_state is not in visited:
            - new_h = heuristic(new_state, goal)
            - Push (new_h, new_state) onto the priority queue.
6. Return visited_count if goal is reached, else None.
7. Repeat steps 3–6 for all three heuristics and record the visited count for each.
8. Print visited counts for h1, h2, h3 and identify the best heuristic (fewest visited states).
9. Stop.
```

---

## Code

```python
import copy
import heapq

# h1: blocks not in their correct position within the goal stack
def h1(state, goal):
    h = 0
    for i in range(3):
        stack = state[i]
        for j in range(len(stack)):
            block = stack[j]

            if j >= len(goal[i]):
                h+=1
            elif goal[i][j] != block:
                h+=1
    return h

# h2: blocks in the wrong stack entirely
def h2(state, goal):
    h = 0
    # Map each block to its target stack index
    goal_stack = {}
    for i in range(3):
        stack = goal[i]
        for block in stack:
            goal_stack[block] = i
    for i in range(3):
        stack = state[i]
        for block in stack:
            if goal_stack.get(block) != i:
                h+=1
    return h

# h3: wrong stack → penalty 2; right stack wrong height → penalty 1
def h3(state, goal):
    # Map each block to its target stack index
    goal_stack = {}
    goal_pos = {}

    for i in range(3):
        stack = goal[i]
        for j in range(len(stack)):
            block = stack[j]
            goal_stack[block] = i
            goal_pos[block] = j
    h = 0
    for i in range(3):
        stack = state[i]
        for j in range(len(stack)):
            block = stack[j]
            if goal_stack.get(block) != i:
                h+=2
            elif goal_pos.get(block) != j:
                h+=1
    return h

# Greedy Best-First Search using only h (no path cost g)
def blockworld(initial, goal, heuristicfn):
    h = heuristicfn(initial, goal)
    # Min-heap: lowest h expanded first
    queue = [(h, initial)]
    visited = []

    while queue:
        h, curr = heapq.heappop(queue)
        if curr in visited:
            continue
        visited.append(curr)

        if curr == goal:
            return len(visited)
        
        for i in range(3):
            stack = curr[i]
            if len(stack) == 0:
                continue
            for j in range(3):
                if i == j:
                    continue
                new = copy.deepcopy(curr)
                # Pick top block from stack i
                block = new[i].pop()
                # Place it on stack j
                new[j].append(block)

                if new not in visited:
                    new_h = heuristicfn(new, goal)
                    heapq.heappush(queue, (new_h, new))
    return None

print("Initial Stack")
init = []
for i in range(3):
    init.append(input().split())
print("Goal Stack")
goal = []
for i in range(3):
    goal.append(input().split())


print("Initial state (3 stacks):")
for i in range(3):
    stack = init[i]
    print(f"Stack {i+1}: ", end="")
    for j in range(len(stack)):
        print(f"{stack[j]}", end=" ")
    print()
print("Goal state (3 stacks):")
for i in range(3):
    stack = goal[i]
    print(f"Stack {i+1} ", end="")
    for j in range(len(stack)):
        print(f"{stack[j]}", end=" ")
    print()

heuristic = [h1,h2,h3]
result = []

# Run once per heuristic and compare
for k in range(3):
    current_h = heuristic[k]
    count = blockworld(init, goal, current_h)
    result.append(count)
    print(f"Heuristic {k+1} visited states: {count}")

min_val = min(result)
best_idx = result.index(min_val) + 1
print(f"\nBest Heuristic: h{best_idx}")
```

---

## Output

```
Initial Stack
A
B C
D
Goal Stack
A B C
D

Initial state (3 stacks):
Stack 1: A 
Stack 2: B C 
Stack 3: D 
Goal state (3 stacks):
Stack 1 A B C 
Stack 2 D 
Stack 3 
Heuristic 1 visited states: 5
Heuristic 2 visited states: 15
Heuristic 3 visited states: 12

Best Heuristic: h1
```



# Experiment 6: Map Colouring using Backtracking

---

## Algorithm

```
Experiment 6: Map Colouring using Backtracking
Objective: Implement the Map Colouring problem using Backtracking.

Input: List of regions, List of available colors, Neighboring regions for each region
Output: Color assigned to each region such that no two adjacent regions share the same color


1. Start.
2. Read the list of regions from the user.
3. Read the list of available colors from the user.
4. Read the neighbors for each region from the user.
5. Define issafe(region, color, assignment):
   a. For each neighbor of the region, check if the neighbor has already been assigned the same color.
   b. If yes, return False. Otherwise return True.
6. Define solve(index, assignment):
   a. If index equals the total number of regions, all regions are colored — return the assignment.
   b. Select the region at the current index.
   c. For each color in the colors list:
      i.  If issafe(region, color, assignment) is True:
          - Assign the color to the region.
          - Recursively call solve(index + 1, assignment).
          - If the recursive call returns a valid assignment, return it.
          - Otherwise, remove the color assignment (backtrack).
   d. If no color works for this region, return None.
7. Call solve(0, {}) to start the search.
8. If a solution is found, print each region with its assigned color.
9. If no solution exists, print "No solution".
10. Stop.
```

---

## Code

```python
# Constraint check: no adjacent region shares the same colour
def issafe(region, color, assignment):
    # Check all adjacent regions
    for neighbor in neighbors[region]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

# Recursive backtracking: colour one region at a time
def solve(index = 0, assignment = None):
    if assignment == None:
        assignment = {}
    # All regions coloured — solution found
    if index == len(regions):
        return assignment
    region = regions[index]
    for color in colors:
        if issafe(region, color, assignment):
            # Try assigning this colour
            assignment[region] = color
            # Recurse to next region
            result = solve(index + 1, assignment)

            if result:
                return result
            # Backtrack: remove colour and try next
            del assignment[region]
    return None
regions = input("Enter regions: ").split()
colors = input("Enter colors: ").split()

neighbors = {}

print("Enter neighbors")
for r in regions:
    neighbors[r] = input(f"{r}: ").split()


print("\nSolving...")
solution = solve()

if solution:
    print("\nSolution")
    for r, c in solution.items():
        print(f"{r} -> {c}")
else:
    print("No solution")
```

---

## Output

```
Enter regions: WA NT SA Q NSW V T
Enter colors: RED GREEN BLUE
Enter neighbors
WA: NT SA 
NT: WA SA Q
SA: WA NT Q NSW V
Q: NT SA NWS
NSW: Q SA V
V: SA NSW
T: 

Solving...

Solution
WA -> RED
NT -> GREEN
SA -> BLUE
Q -> RED
NSW -> GREEN
V -> RED
T -> RED
```



# Experiment 7: Crypt-Arithmetic Puzzle Solver

---

## Algorithm

```
Experiment 7: Crypt-Arithmetic Puzzle Solver
Objective: Find digit assignments for letters in crypt-arithmetic puzzles so that the given equation holds true.

Input: Three hardcoded crypt-arithmetic puzzles (EAT+THAT=APPLE, POINT+ZERO=ENERGY, CROSS+ROADS=DANGER)
Output: Digit assigned to each letter, Verified numeric form of the equation for each puzzle

Puzzles: EAT + THAT = APPLE,  POINT + ZERO = ENERGY,  CROSS + ROADS = DANGER

1. Start.
2. For each puzzle:
   a. Parse the puzzle string to extract the addend words and the result word.
   b. Collect all unique letters across all words.
   c. If the number of unique letters exceeds 10, print "No solution possible" and skip.
   d. Identify the first letter of each word (these cannot be assigned digit 0).
3. Define get_number(word, assignment): convert a word to its numeric value using the current digit assignment.
4. Define check(assignment): sum the numeric values of all addends and verify it equals the numeric value of the result word.
5. Define backtrack(index, assignment):
   a. If index equals the number of unique letters, call check(assignment).
      - If True, return the assignment as the solution.
      - Else return None.
   b. For the current letter (letters[index]), try each digit 0–9:
      i.  Skip if the digit is already used.
      ii. Skip if the letter is a leading letter and the digit is 0.
      iii.Assign the digit, mark it as used, and recurse to the next letter.
      iv. If recursion returns a solution, propagate it up.
      v.  Otherwise un-assign the digit and mark it as unused (backtrack).
   c. If no digit works, return None.
6. Call backtrack(0, {}) to find the solution.
7. If a solution is found, print the digit assignment for each letter and verify the equation numerically.
8. If no solution is found, print "No solution".
9. Repeat for all three puzzles.
10. Stop.
```

---

## Code

```python
# Solve one crypt-arithmetic equation by backtracking
def solvepuzzle(puzzle):
    print("Solving: ", puzzle)
    # Split into left-hand side and result
    left,result = puzzle.split('=')
    words = left.split("+")
    all_words = words + [result]

    letters = []
    first_letter = []
    for word in all_words:
        # Leading letters cannot be assigned 0
        first_letter.append(word[0])
        for ch in word:
            if ch not in letters:
                letters.append(ch)
    # More than 10 unique letters → impossible
    if(len(letters) > 10):
        print("No solution possible\n")
        return None

    # Track which digits are already assigned
    used = [False] * 10

    # Convert a word to its integer value using current assignment
    def get_number(word, assignment):
        num = ""
        for ch in word:
            num+=str(assignment[ch])
        return int(num)
    # Verify the equation holds for the current assignment
    def check(assignment):
        total = 0
        for word in words:
            total += get_number(word,assignment)
        return total == get_number(result,assignment)
    
    # Assign digits to letters one by one
    def backtrack(index, assignment):
        if index == len(letters):
            if check(assignment):
                return assignment
            return None
        ch = letters[index]
        for digit in range(10):
            if used[digit]:
                continue
            # No leading zeros
            if ch in first_letter and digit == 0:
                continue
            assignment[ch] = digit
            used[digit] = True

            answer = backtrack(index + 1, assignment)

            if answer:
                return answer
            # Backtrack: free this digit
            used[digit] = False
            del assignment[ch]
        return None
    solution = backtrack(0, {})
    if solution:
        print("Solution Found")
        for ch in sorted(solution):
            print(f"{ch} = {solution[ch]}")
        left_val = []
        for word in words:
            left_val.append(get_number(word, solution))
        right_val = get_number(result, solution)

        print("Equation:")
        print(f"{words[0]} + {words[1]} = {result}")
        print(f"{left_val[0]} + {left_val[1]} = {right_val}")
    else:
        print("No solution")
    print()

print("\n --- Crypt Arithmetic Solver ---")
puzzles = [
    "EAT+THAT=APPLE",
    "POINT+ZERO=ENERGY",
    "CROSS+ROADS=DANGER"
]

for p in puzzles:
    print("-" * 40)
    solvepuzzle(p)
```

---

## Output

```

 --- Crypt Arithmetic Solver ---
----------------------------------------
Solving:  EAT+THAT=APPLE
Solution Found
A = 1
E = 8
H = 2
L = 3
P = 0
T = 9
Equation:
EAT + THAT = APPLE
819 + 9219 = 10038

----------------------------------------
Solving:  POINT+ZERO=ENERGY
Solution Found
E = 1
G = 7
I = 5
N = 0
O = 8
P = 9
R = 6
T = 4
Y = 2
Z = 3
Equation:
POINT + ZERO = ENERGY
98504 + 3168 = 101672

----------------------------------------
Solving:  CROSS+ROADS=DANGER
Solution Found
A = 5
C = 9
D = 1
E = 4
G = 7
N = 8
O = 2
R = 6
S = 3
Equation:
CROSS + ROADS = DANGER
96233 + 62513 = 158746
```



# Experiment 8: Tic-Tac-Toe using Minimax

---

## Algorithm

```
Experiment 8: Tic-Tac-Toe using Minimax
Objective: Implement Tic-Tac-Toe using the Minimax adversarial search algorithm. The human plays X and the AI plays O.

Input: Player's chosen board position (1–9) at each turn
Output: Board state displayed after each move, Final game result — Player Wins, AI Wins, or Draw


1. Start.
2. Initialize a 3x3 board with all cells set to '_' (empty).
3. Define evaluate(board):
   a. Check all rows, columns, and both diagonals.
   b. Return +10 if X has three in a row, -10 if O has three in a row, 0 otherwise.
4. Define moves_left(board): return True if any cell contains '_', else False.
5. Define minimax(board, isMax):
   a. Compute score = evaluate(board). If score is +10 or -10, return it.
   b. If no moves are left, return 0 (draw).
   c. If isMax (X's turn):
      - Try every empty cell, place X, recurse with isMax=False.
      - Return the maximum score found.
   d. Else (O's turn):
      - Try every empty cell, place O, recurse with isMax=True.
      - Return the minimum score found.
   e. Restore the cell after each recursive call.
6. Define best_move(board):
   a. For every empty cell, place O and call minimax(board, True).
   b. Return the cell (row, col) that yields the minimum score.
7. Game loop — repeat while the board has moves left and no winner:
   a. Display the current board.
   b. Read the human's move (1–9) and map to (row, col).
   c. If the cell is already taken, prompt again.
   d. Place X on the chosen cell.
   e. If the game is over (X wins or board full), break.
   f. Compute the AI's best move and place O.
8. Display the final board.
9. Evaluate the final board and print the result: "You Win!", "AI Wins!", or "Draw!".
10. Stop.
```

---

## Code

```python
import math

def printBoard(board):
    print()
    for i in range(3):
        print(f"{board[i][0]} | {board[i][1]} | {board[i][2]}")
        if i < 2:
            print("--+---+--")
    print()

# Score the board: +10 X wins, -10 O wins, 0 otherwise
def evaluate(board):
    for row in board:
        if row[0] == row[1] == row[2]:
            if row[0] == "X":
                return 10
            elif row[0] == 'O':
                return -10
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col]:
            if board[0][col] == "X":
                return 10
            elif board[0][col] == "O":
                return -10
    if (board[0][0] == board[1][1] == board[2][2]) or (board[0][2] == board[1][1] == board[2][0]):
        if board[1][1] == "X":
            return 10
        elif board[1][1] == "O":
            return -10
    return 0

# Check if any empty cell remains
def moves_left(board):
    for row in board:
        if '_' in row:
            return True
    return False

# Minimax: X maximises, O minimises score
def minimax(board, isMax):
    score = evaluate(board)
    # Terminal: someone already won
    if score == 10 or score == -10:
        return score
    # Terminal: board full — draw
    if not moves_left(board):
        return 0
    # X's turn — pick highest score
    if isMax:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == "_":
                    board[i][j] = "X"
                    best = max(best, minimax(board, False))
                    board[i][j] = '_'
        return best
    else:
        # O's turn — pick lowest score
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '_':
                    board[i][j] = 'O'
                    best = min(best, minimax(board, True))
                    board[i][j] = '_'
        return best
    
# Find AI's optimal move using minimax
def best_move(board):
    move = (-1,-1)
    # O minimises — start with worst case
    bestValue = math.inf
    for i in range(3):
        for j in range(3):
            if board[i][j] == '_':
                board[i][j] = 'O'
                moveValue = minimax(board, True)
                board[i][j] = '_'
                if moveValue < bestValue:
                    bestValue = moveValue
                    move = (i,j)
    return move

def play_game():
    board = [
        ['_','_', '_'],
        ['_','_', '_'],
        ['_','_', '_']
    ]
    print("TIC TAC TOE")
    print("You = X")
    print("AI = O")
    while moves_left(board) and evaluate(board) == 0:
        printBoard(board)
        pos = int(input("Enter position (1-9): "))
        # Map position 1-9 to (row, col)
        row = (pos-1) // 3
        col = (pos-1) % 3

        if board[row][col] != '_':
            print("Cell Already Filled!")
            continue
        board[row][col] = "X"
        if evaluate(board) != 0 or not moves_left(board):
            break
        move = best_move(board)
        board[move[0]][move[1]] = "O"

    printBoard(board)
    score = evaluate(board)
    if score == 10:
        print("You Win!")
    elif score == -10:
        print("AI Wins!")
    else:
        print("Draw!")
play_game()
```

---

## Output

```
TIC TAC TOE
You = X
AI = O

_ | _ | _
--+---+--
_ | _ | _
--+---+--
_ | _ | _

Enter position (1-9): 1

X | _ | _
--+---+--
_ | O | _
--+---+--
_ | _ | _

Enter position (1-9): 2

X | X | O
--+---+--
_ | O | _
--+---+--
_ | _ | _

Enter position (1-9): 4

X | X | O
--+---+--
X | O | _
--+---+--
O | _ | _

AI Wins!
```



# Experiment 9: Alpha-Beta Pruning

---

## Algorithm

```
Experiment 9: Alpha-Beta Pruning
Objective: Construct a pruned game tree using the Alpha-Beta pruning algorithm.

Input: Hardcoded leaf node values, branching factor of 2, tree depth of 4, MIN moves first
Output: Pruning notification at each pruned node (MAX or MIN), Final minimax value at the root

Given leaf values: [5, 3, 2, 4, 1, 3, 6, 2, 8, 7, 5, 1, 3, 4], branching factor = 2, depth = 4 plies,
MIN makes the first move, nodes generated right to left.

1. Start.
2. Store the leaf node values. Reverse the list to simulate right-to-left node generation.
3. Initialize a global index = 0 to read leaf values in order.
4. Define alphabeta(depth, isMax, alpha, beta):
   a. If depth == 4 (leaf node):
      - Read values[index], increment index, and return the value.
   b. If isMax (Maximizer's turn):
      - Initialize best = -infinity.
      - For each of the 2 children:
        i.  Recursively call alphabeta(depth+1, False, alpha, beta).
        ii. Update best = max(best, returned_value).
        iii.Update alpha = max(alpha, best).
        iv. If beta <= alpha, print "Pruned at MAX Node" and stop generating children (break).
      - Return best.
   c. Else (Minimizer's turn):
      - Initialize best = +infinity.
      - For each of the 2 children:
        i.  Recursively call alphabeta(depth+1, True, alpha, beta).
        ii. Update best = min(best, returned_value).
        iii.Update beta = min(beta, best).
        iv. If beta <= alpha, print "Pruned at MIN Node" and stop generating children (break).
      - Return best.
5. Call alphabeta(0, False, -infinity, +infinity) since MIN moves first at the root.
6. Print the final minimax value of the root node.
7. Stop.
```

---

## Code

```python
import math
# Leaf node values from the problem statement
values = [5, 3, 2, 4, 1, 3, 6, 2, 8, 7, 5, 1, 3, 4]
# Reverse to simulate right-to-left generation
values.reverse()

# Global pointer into leaf values
index = 0

def alphabeta(depth, isMax, alpha, beta):
    global index
    # Reached leaf depth — return actual value
    if depth == 4:
        value = values[index]
        # Advance to next leaf
        index+=1
        return value
    # Maximiser node
    if isMax:
        best = -math.inf
        for i in range(2):
            value = alphabeta(depth+1, False, alpha, beta)
            best = max(best, value)
            # Update alpha (best MAX can guarantee)
            alpha = max(alpha, best)
            # Prune remaining children
            if beta <= alpha:
                print("Pruned at MAX Node")
                break
        return best
    else:
        best = math.inf
        for i in range(2):
            value = alphabeta(depth + 1, True, alpha, beta)
            best = min(best, value)
            # Update beta (best MIN can guarantee)
            beta = min(beta, best)
            # Prune remaining children
            if beta <= alpha:
                print("Pruned at MIN node")
                break
        return best
    
print("Alpha-Beta Pruning")
# Root is MIN (MIN moves first per problem)
result = alphabeta(0, False, -math.inf, math.inf)
print("Final Result = ", result)
```

---

## Output

```
Alpha-Beta Pruning
Pruned at MAX Node
Pruned at MAX Node
Pruned at MIN node
Final Result =  3
```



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

# Compute full round-trip cost (closes the cycle)
def total_distance(route, graph):
    # 1. Create a full loop that ends where it started
    # Return to starting city
    full_loop = route + [route[0]]
    
    total = 0
    
    # 2. Look at each leg of the journey side-by-side
    for i in range(len(full_loop) - 1):
        current_stop = full_loop[i]
        next_stop = full_loop[i+1]
        
        # 3. Add the distance between these two stops
        total += graph[current_stop][next_stop]
        
    return total


# Generate all swap-pair neighbours
def get_neighbors(route):
    neighbors = []
    
    # Loop through every position except the very last one
    for i in range(len(route)-1):
        for j in range(i+1, len(route)):
            new_route = route.copy()

            # Swap cities
            # Swap two cities to create a neighbour
            new_route[i], new_route[j] = new_route[j], new_route[i]

            neighbors.append(new_route)
    return neighbors

# Steepest-ascent hill climbing for TSP
def hill_climbing(graph):
    n = len(graph)
    current_route = list(range(n))
    # Random starting route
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
        # No improvement → local minimum, stop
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

# Compute full round-trip cost (closes the cycle)
def total_distance(route, graph):
    # 1. Create a full loop that ends where it started
    # Return to starting city
    full_loop = route + [route[0]]
    
    total = 0
    
    # 2. Look at each leg of the journey side-by-side
    for i in range(len(full_loop) - 1):
        current_stop = full_loop[i]
        next_stop = full_loop[i+1]
        
        # 3. Add the distance between these two stops
        total += graph[current_stop][next_stop]
        
    return total


# Single random swap to produce one neighbour
def get_neighbor(route):
    new_route = route.copy()
    i = random.randint(0, len(route) - 1)
    j = random.randint(0, len(route) - 1)
    new_route[i], new_route[j] = new_route[j], new_route[i]
    return new_route

# SA: accept worse solutions probabilistically to escape local minima
def simulated_annealing(graph):
    n = len(graph)
    current_route = list(range(n))
    random.shuffle(current_route)

    current_cost = total_distance(current_route, graph)
    # Snapshot of best solution so far
    best_route = current_route.copy()
    best_cost = current_cost

    # High temp = more exploration
    temperature = 100
    # Cooling rate applied every iteration
    cooling = 0.95

    print("Initial Route :", current_route)
    print("Initial Distance :", current_cost)

    while temperature > 1:
        new_route = get_neighbor(current_route)
        new_cost = total_distance(new_route, graph)
        # Positive diff = worse route
        diff = new_cost - current_cost
        if diff < 0 or random.random() < math.exp(-diff/temperature):
            current_route = new_route
            current_cost = new_cost

            if current_cost < best_cost:
                # Snapshot of best solution so far
                best_route = current_route.copy()
                best_cost = current_cost
                print("Better Route: ", best_route)
                print("Distance: ", best_cost)

        # Cool down every iteration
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