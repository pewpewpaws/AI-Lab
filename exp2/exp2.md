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
def waterjug(jugA,jugB,D):
    stack = [[0,0]]
    visited = []
    s = ""
    while stack:
        x,y = stack.pop()
        if([x, y] in visited):
            continue
        visited.append([x,y])
        s+=f"({x}, {y}) -> "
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
        t = min(jugB-y, x)
        stack.append([x-t, y+t])

        # Pour from jugB to jugA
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
