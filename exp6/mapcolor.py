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