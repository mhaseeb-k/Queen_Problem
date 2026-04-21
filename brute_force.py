# The 8 Queens Problem: Place 8 queens on an 8x8 chessboard such that no two queens attack each other.

def check_diagonals(position, i, j):
    if (abs(int(position[i]) - int(position[j])) == abs(i - j)):
        return True
    return False

def fitness_score(position):
    conflict = 0

    for i in range(8):
        j = i + 1
        while j != 8:
            # Row check
            if (position[i] == position[j]):
                conflict += 1
                # print("Row conflict at ",i, " and ",j)
            # Diagonal check
            if (check_diagonals(position, i, j)):
                conflict += 1
                # print("Diagonal conflict at ",i, " and ",j)

            j += 1

    return 28 - conflict

total_combinations = 8**8
solution = 0

for i in range(total_combinations):
    position = format(i, '08o')
    
    if fitness_score(position) == 28:
        solution += 1
        print(f"Solution found: {position}")

print("Total solutions found = ", solution)