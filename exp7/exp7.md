# Experiment 7: Crypt-Arithmetic Puzzle Solver

---

## Algorithm

```
Experiment 7: Crypt-Arithmetic Puzzle Solver
Objective: Find digit assignments for letters in crypt-arithmetic puzzles so that the given equation holds true.

Input: Three hardcoded crypt-arithmetic puzzles (EAT+THAT=APPLE, POINT+ZERO=ENERGY, CROSS+ROADS=DANGER)
Output: Digit assigned to each letter, Verified numeric form of the equation for each puzzle

Puzzles: EAT + THAT = APPLE,  POINT + ZERO = ENERGY,  CROSS + ROADS = DANGER

1. Start.
2. For each puzzle:
   a. Parse the puzzle string to extract the addend words and the result word.
   b. Collect all unique letters across all words.
   c. If the number of unique letters exceeds 10, print "No solution possible" and skip.
   d. Identify the first letter of each word (these cannot be assigned digit 0).
3. Define get_number(word, assignment): convert a word to its numeric value using the current digit assignment.
4. Define check(assignment): sum the numeric values of all addends and verify it equals the numeric value of the result word.
5. Define backtrack(index, assignment):
   a. If index equals the number of unique letters, call check(assignment).
      - If True, return the assignment as the solution.
      - Else return None.
   b. For the current letter (letters[index]), try each digit 0–9:
      i.  Skip if the digit is already used.
      ii. Skip if the letter is a leading letter and the digit is 0.
      iii.Assign the digit, mark it as used, and recurse to the next letter.
      iv. If recursion returns a solution, propagate it up.
      v.  Otherwise un-assign the digit and mark it as unused (backtrack).
   c. If no digit works, return None.
6. Call backtrack(0, {}) to find the solution.
7. If a solution is found, print the digit assignment for each letter and verify the equation numerically.
8. If no solution is found, print "No solution".
9. Repeat for all three puzzles.
10. Stop.
```

---

## Code

```python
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
```

---

## Output

```

 --- Crypt Arithmetic Solver ---
----------------------------------------
Solving:  EAT+THAT=APPLE
Solution Found
A = 1
E = 8
H = 2
L = 3
P = 0
T = 9
Equation:
EAT + THAT = APPLE
819 + 9219 = 10038

----------------------------------------
Solving:  POINT+ZERO=ENERGY
Solution Found
E = 1
G = 7
I = 5
N = 0
O = 8
P = 9
R = 6
T = 4
Y = 2
Z = 3
Equation:
POINT + ZERO = ENERGY
98504 + 3168 = 101672

----------------------------------------
Solving:  CROSS+ROADS=DANGER
Solution Found
A = 5
C = 9
D = 1
E = 4
G = 7
N = 8
O = 2
R = 6
S = 3
Equation:
CROSS + ROADS = DANGER
96233 + 62513 = 158746
```
