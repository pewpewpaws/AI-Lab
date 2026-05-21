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
def issafe(region, color, assignment):
    for neighbor in neighbors[region]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def solve(index = 0, assignment = None):
    if assignment == None:
        assignment = {}
    if index == len(regions):
        return assignment
    region = regions[index]
    for color in colors:
        if issafe(region, color, assignment):
            assignment[region] = color
            result = solve(index + 1, assignment)

            if result:
                return result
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
