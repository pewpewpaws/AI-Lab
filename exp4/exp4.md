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

def isvalid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3: return False
    if m > 0 and m < c: return False
    if 3-m > 0 and 3-m < 3-c: return False
    return True

def heuristic(state):
    m,c, boat = state
    return m+c

def get_neighbors(state):
    m,c,boat = state
    neighbors = []
    moves = [
        (0,1), (0,2),
        (2,0), (1,0),
        (1,1)
    ]
    for m_move, c_move in moves:
        if boat == 1:
            new_m, new_c = m-m_move, c-c_move
            new_boat = 0
        else:
            new_m, new_c = m+m_move, c+c_move
            new_boat = 1
        if isvalid(new_m, new_c):
            neighbors.append((new_m, new_c, new_boat))
    return neighbors

def astar(mcount, ccount):
    start = (mcount,ccount,1)
    goal = (0,0,0)
    h = heuristic(start)
    g = 0
    f = g+h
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
