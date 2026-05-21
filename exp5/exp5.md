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

def h2(state, goal):
    h = 0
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

def h3(state, goal):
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

def blockworld(initial, goal, heuristicfn):
    h = heuristicfn(initial, goal)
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
                block = new[i].pop()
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
