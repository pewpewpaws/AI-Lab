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