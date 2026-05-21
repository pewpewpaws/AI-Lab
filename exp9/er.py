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
