# Experiment 9: Alpha-Beta Pruning

---

## Algorithm

```
Experiment 9: Alpha-Beta Pruning
Objective: Construct a pruned game tree using the Alpha-Beta pruning algorithm.

Input: Hardcoded leaf node values, branching factor of 2, tree depth of 4, MIN moves first
Output: Pruning notification at each pruned node (MAX or MIN), Final minimax value at the root

Given leaf values: [5, 3, 2, 4, 1, 3, 6, 2, 8, 7, 5, 1, 3, 4], branching factor = 2, depth = 4 plies,
MIN makes the first move, nodes generated right to left.

1. Start.
2. Store the leaf node values. Reverse the list to simulate right-to-left node generation.
3. Initialize a global index = 0 to read leaf values in order.
4. Define alphabeta(depth, isMax, alpha, beta):
   a. If depth == 4 (leaf node):
      - Read values[index], increment index, and return the value.
   b. If isMax (Maximizer's turn):
      - Initialize best = -infinity.
      - For each of the 2 children:
        i.  Recursively call alphabeta(depth+1, False, alpha, beta).
        ii. Update best = max(best, returned_value).
        iii.Update alpha = max(alpha, best).
        iv. If beta <= alpha, print "Pruned at MAX Node" and stop generating children (break).
      - Return best.
   c. Else (Minimizer's turn):
      - Initialize best = +infinity.
      - For each of the 2 children:
        i.  Recursively call alphabeta(depth+1, True, alpha, beta).
        ii. Update best = min(best, returned_value).
        iii.Update beta = min(beta, best).
        iv. If beta <= alpha, print "Pruned at MIN Node" and stop generating children (break).
      - Return best.
5. Call alphabeta(0, False, -infinity, +infinity) since MIN moves first at the root.
6. Print the final minimax value of the root node.
7. Stop.
```

---

## Code

```python
import math
values = [5, 3, 2, 4, 1, 3, 6, 2, 8, 7, 5, 1, 3, 4]
values.reverse()

index = 0

def alphabeta(depth, isMax, alpha, beta):
    global index
    if depth == 4:
        value = values[index]
        index+=1
        return value
    if isMax:
        best = -math.inf
        for i in range(2):
            value = alphabeta(depth+1, False, alpha, beta)
            best = max(best, value)
            alpha = max(alpha, best)
            if beta <= alpha:
                print("Pruned at MAX Node")
                break
        return best
    else:
        best = math.inf
        for i in range(2):
            value = alphabeta(depth + 1, True, alpha, beta)
            best = min(best, value)
            beta = min(beta, best)
            if beta <= alpha:
                print("Pruned at MIN node")
                break
        return best
    
print("Alpha-Beta Pruning")
result = alphabeta(0, False, -math.inf, math.inf)
print("Final Result = ", result)
```

---

## Output

```
Alpha-Beta Pruning
Pruned at MAX Node
Pruned at MAX Node
Pruned at MIN node
Final Result =  3
```
