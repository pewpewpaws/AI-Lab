NEIGHBORS = {
   0: [1, 3],    1: [0, 2, 4],    2: [1, 5],
   3: [0, 4, 6], 4: [1, 3, 5, 7], 5: [2, 4, 8],
   6: [3, 7],    7: [4, 6, 8],    8: [5, 7]
}


def print_matrix(state):
   for i in range(0, 9, 3):
       print(state[i], state[i+1], state[i+2])


def solve_bfs(start, goal):
   queue = [[start, 0]]
   visited = []
  
   while queue:
       curr, moves = queue.pop(0)
      
       if curr in visited:
           continue
       visited.append(curr)
       if curr == goal:
           return moves, len(visited)
      
       zero_idx = curr.index(0)
      
       for nxt_idx in NEIGHBORS[zero_idx]:
           nxt_list = list(curr)
           nxt_list[zero_idx], nxt_list[nxt_idx] = nxt_list[nxt_idx], nxt_list[zero_idx]
          
           if nxt_list not in visited:
               queue.append([nxt_list, moves + 1])
              
   return None




init_state = list(map(int, input("Initial State: ").split()))
goal_state = list(map(int, input("Goal State:    ").split()))

print("\n--- Initial Board ---")
print_matrix(init_state)


print("\n--- Goal Board ---")
print_matrix(goal_state)


print("\nSearching...")
result = solve_bfs(init_state, goal_state)


if result:
   moves, visited_count = result
   print(f"\nSuccess! Solved in {moves} moves.")
   print(f"Total visited states: {visited_count}")
else:
   print("\nNo solution found.")