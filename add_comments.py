import os

base = "/home/anair/Coding/AI Lab"

comments = {
"exp1/8puzzlebfs.py": {
    "NEIGHBORS = {": "# Valid swap positions for the blank tile at each grid index",
    "def print_matrix": "# Print the flat 9-element state as a 3x3 grid",
    "def solve_bfs": "# BFS: explores states level by level, guarantees minimum moves",
    "queue = [[start, 0]]": "# Queue entries: [state, move_count]",
    "queue.pop(0)": "# Dequeue from front — FIFO order",
    "if curr in visited:": "# Skip already-explored states",
    "zero_idx = curr.index(0)": "# Find blank tile position",
    "for nxt_idx in NEIGHBORS": "# Try every valid blank swap",
    "nxt_list[zero_idx], nxt_list[nxt_idx]": "# Swap blank with neighbour tile",
},
"exp2/waterjugdfs.py": {
    "def waterjug": "# DFS solution for water jug problem",
    "stack = [[0,0]]": "# Start: both jugs empty",
    "stack.pop()": "# DFS: pop from top (LIFO)",
    "if([x, y] in visited":  "# Skip already-seen states",
    "s+=f": "# Record path as string",
    "if x == D or y == D:": "# Goal: either jug has exactly D litres",
    "t = min(jugB-y, x)": "# Pour A→B: limited by space in B or water in A",
    "t = min(jugA-x, y)": "# Pour B→A: limited by space in A or water in B",
},
"exp3/8puzzleastar.py": {
    "NEIGHBORS = {": "# Valid blank-tile swap positions for each grid index",
    "def heuristic": "# Misplaced-tiles heuristic: count tiles not in goal position",
    "def astar": "# A*: expands lowest f=g+h state first",
    "pq = [(f, g, initial)]": "# Min-heap entries: (f, g, state)",
    "heapq.heappop(pq)": "# Always expand the state with lowest f",
    "new_g = g+1": "# Each move costs 1",
    "new_h = heuristic": "# Re-evaluate heuristic for new state",
    "heapq.heappush": "# Add to priority queue",
},
"exp4/mc.py": {
    "def isvalid": "# Check no group of missionaries is outnumbered on either bank",
    "if m < 0 or c < 0": "# Bounds check",
    "if m > 0 and m < c:": "# Left bank: missionaries outnumbered",
    "if 3-m > 0 and 3-m < 3-c:": "# Right bank: missionaries outnumbered",
    "def heuristic": "# h = people remaining on left bank (to be transported)",
    "moves = [": "# Possible boat loads: (missionaries, cannibals)",
    "if boat == 1:": "# Boat on left → send people right",
    "new_boat = 0": "# Boat moves to right",
    "new_boat = 1": "# Boat moves back left",
    "start = (mcount,ccount,1)": "# State: (M_left, C_left, boat_side); 1=left, 0=right",
    "pq = [(f, g, start, [start])]": "# Track full path alongside state",
},
"exp5/blockworld.py": {
    "def h1": "# h1: blocks not in their correct position within the goal stack",
    "def h2": "# h2: blocks in the wrong stack entirely",
    "def h3": "# h3: wrong stack → penalty 2; right stack wrong height → penalty 1",
    "goal_stack = {}": "# Map each block to its target stack index",
    "def blockworld": "# Greedy Best-First Search using only h (no path cost g)",
    "queue = [(h, initial)]": "# Min-heap: lowest h expanded first",
    "block = new[i].pop()": "# Pick top block from stack i",
    "new[j].append(block)": "# Place it on stack j",
    "for k in range(3):": "# Run once per heuristic and compare",
},
"exp6/mapcolor.py": {
    "def issafe": "# Constraint check: no adjacent region shares the same colour",
    "for neighbor in neighbors": "# Check all adjacent regions",
    "def solve": "# Recursive backtracking: colour one region at a time",
    "if index == len(regions)": "# All regions coloured — solution found",
    "assignment[region] = color": "# Try assigning this colour",
    "result = solve(index + 1": "# Recurse to next region",
    "del assignment[region]": "# Backtrack: remove colour and try next",
},
"exp7/crypt.py": {
    "def solvepuzzle": "# Solve one crypt-arithmetic equation by backtracking",
    "left,result = puzzle.split": "# Split into left-hand side and result",
    "first_letter.append": "# Leading letters cannot be assigned 0",
    "if(len(letters) > 10":  "# More than 10 unique letters → impossible",
    "used = [False] * 10": "# Track which digits are already assigned",
    "def get_number": "# Convert a word to its integer value using current assignment",
    "def check": "# Verify the equation holds for the current assignment",
    "def backtrack": "# Assign digits to letters one by one",
    "if ch in first_letter and digit == 0:": "# No leading zeros",
    "used[digit] = False": "# Backtrack: free this digit",
},
"exp8/tictactoe.py": {
    "def evaluate": "# Score the board: +10 X wins, -10 O wins, 0 otherwise",
    "def moves_left": "# Check if any empty cell remains",
    "def minimax": "# Minimax: X maximises, O minimises score",
    "if score == 10 or score == -10:": "# Terminal: someone already won",
    "if not moves_left(board):": "# Terminal: board full — draw",
    "if isMax:": "# X's turn — pick highest score",
    "best = math.inf": "# O's turn — pick lowest score",
    "def best_move": "# Find AI's optimal move using minimax",
    "bestValue = math.inf": "# O minimises — start with worst case",
    "row = (pos-1) // 3": "# Map position 1-9 to (row, col)",
},
"exp9/er.py": {
    "values = [5": "# Leaf node values from the problem statement",
    "values.reverse()": "# Reverse to simulate right-to-left generation",
    "index = 0": "# Global pointer into leaf values",
    "if depth == 4:": "# Reached leaf depth — return actual value",
    "index+=1": "# Advance to next leaf",
    "if isMax:": "# Maximiser node",
    "alpha = max(alpha, best)": "# Update alpha (best MAX can guarantee)",
    "if beta <= alpha:": "# Prune remaining children",
    "beta = min(beta, best)": "# Update beta (best MIN can guarantee)",
    "result = alphabeta(0, False": "# Root is MIN (MIN moves first per problem)",
},
"exp10/tsphill.py": {
    "def total_distance": "# Compute full round-trip cost (closes the cycle)",
    "full_loop = route + [route[0]]": "# Return to starting city",
    "def get_neighbors": "# Generate all swap-pair neighbours",
    "new_route[i], new_route[j]": "# Swap two cities to create a neighbour",
    "def hill_climbing": "# Steepest-ascent hill climbing for TSP",
    "random.shuffle(current_route)": "# Random starting route",
    "if best_cost >= current_cost:": "# No improvement → local minimum, stop",
},
"exp11/tspannealing.py": {
    "def total_distance": "# Compute full round-trip cost (closes the cycle)",
    "full_loop = route + [route[0]]": "# Return to starting city",
    "def get_neighbor": "# Single random swap to produce one neighbour",
    "def simulated_annealing": "# SA: accept worse solutions probabilistically to escape local minima",
    "temperature = 100": "# High temp = more exploration",
    "cooling = 0.95": "# Cooling rate applied every iteration",
    "diff = new_cost - current_cost": "# Positive diff = worse route",
    "math.exp(-diff/temperature)": "# Acceptance probability decreases as temp falls",
    "temperature *= cooling": "# Cool down every iteration",
    "best_route = current_route.copy()": "# Snapshot of best solution so far",
},
}

py_files = {
    1:"8puzzlebfs.py",2:"waterjugdfs.py",3:"8puzzleastar.py",
    4:"mc.py",5:"blockworld.py",6:"mapcolor.py",
    7:"crypt.py",8:"tictactoe.py",9:"er.py",
    10:"tsphill.py",11:"tspannealing.py"
}

def add_comments(code, cmap):
    lines = code.split('\n')
    out = []
    for line in lines:
        stripped = line.lstrip()
        matched = None
        for pattern, comment in cmap.items():
            if stripped.startswith(pattern):
                matched = comment
                break
        if matched:
            indent = len(line) - len(stripped)
            out.append(' ' * indent + matched)
        out.append(line)
    return '\n'.join(out)

def read(path):
    with open(path) as f: return f.read().rstrip()

combined = ["---\ntitle: \"AI Lab Record\"\ngeometry: margin=2cm\ncolorlinks: true\n---\n"]

for n in range(1, 12):
    d = os.path.join(base, f"exp{n}")
    key = f"exp{n}/{py_files[n]}"
    algo = read(os.path.join(d, "algo.txt"))
    raw_code = read(os.path.join(d, py_files[n]))
    commented_code = add_comments(raw_code, comments.get(key, {}))
    op = read(os.path.join(d, "op.txt"))
    title = algo.splitlines()[0]

    combined.append(f"""# {title}

---

## Algorithm

```
{algo}
```

---

## Code

```python
{commented_code}
```

---

## Output

```
{op}
```

\\newpage
""")

with open(os.path.join(base, "lab_report.md"), "w") as f:
    f.write('\n'.join(combined))
print("Done: lab_report.md regenerated with comments")
