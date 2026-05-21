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