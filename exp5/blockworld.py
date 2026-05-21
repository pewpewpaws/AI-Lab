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