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