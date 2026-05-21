def solvepuzzle(puzzle):
    print("Solving: ", puzzle)
    left,result = puzzle.split('=')
    words = left.split("+")
    all_words = words + [result]

    letters = []
    first_letter = []
    for word in all_words:
        first_letter.append(word[0])
        for ch in word:
            if ch not in letters:
                letters.append(ch)
    if(len(letters) > 10):
        print("No solution possible\n")
        return None

    used = [False] * 10

    def get_number(word, assignment):
        num = ""
        for ch in word:
            num+=str(assignment[ch])
        return int(num)
    def check(assignment):
        total = 0
        for word in words:
            total += get_number(word,assignment)
        return total == get_number(result,assignment)
    
    def backtrack(index, assignment):
        if index == len(letters):
            if check(assignment):
                return assignment
            return None
        ch = letters[index]
        for digit in range(10):
            if used[digit]:
                continue
            if ch in first_letter and digit == 0:
                continue
            assignment[ch] = digit
            used[digit] = True

            answer = backtrack(index + 1, assignment)

            if answer:
                return answer
            used[digit] = False
            del assignment[ch]
        return None
    solution = backtrack(0, {})
    if solution:
        print("Solution Found")
        for ch in sorted(solution):
            print(f"{ch} = {solution[ch]}")
        left_val = []
        for word in words:
            left_val.append(get_number(word, solution))
        right_val = get_number(result, solution)

        print("Equation:")
        print(f"{words[0]} + {words[1]} = {result}")
        print(f"{left_val[0]} + {left_val[1]} = {right_val}")
    else:
        print("No solution")
    print()

print("\n --- Crypt Arithmetic Solver ---")
puzzles = [
    "EAT+THAT=APPLE",
    "POINT+ZERO=ENERGY",
    "CROSS+ROADS=DANGER"
]

for p in puzzles:
    print("-" * 40)
    solvepuzzle(p)