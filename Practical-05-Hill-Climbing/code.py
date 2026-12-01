# Practical 5: Hill Climbing Algorithm (8-Queens Problem)

import random


def conflicts(board):
    # Count pairs of queens attacking each other (same column or diagonal)
    count = 0
    for i in range(8):
        for j in range(i + 1, 8):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                count += 1
    return count


def hill_climbing(board):
    step = 0
    print(f"Initial Board: {board} | Conflicts (h) = {conflicts(board)}")

    while True:
        current_h = conflicts(board)
        best_h = current_h
        best_board = board[:]

        # Evaluate all neighbors by moving one queen within its row
        for row in range(8):
            for col in range(8):
                if board[row] == col:
                    continue
                new_board = board[:]
                new_board[row] = col
                score = conflicts(new_board)
                if score < best_h:
                    best_h = score
                    best_board = new_board

        # Stop if no neighbor improves the current state
        if best_h >= current_h:
            break

        step += 1
        board = best_board
        print(f"Step {step}:        {board} | Conflicts (h) = {best_h}")

    return board


raw = input("Enter 8 queen column positions for rows 0-7 (or press Enter for random): ").strip()
board = list(map(int, raw.split())) if raw else [random.randint(0, 7) for _ in range(8)]

board = hill_climbing(board)

# Random restart if stuck in a local minimum
restarts = 0
while conflicts(board) > 0 and restarts < 50:
    restarts += 1
    print(f"\nLocal minimum reached. Random Restart #{restarts}...")
    board = hill_climbing([random.randint(0, 7) for _ in range(8)])

print("\nFinal 8-Queens Board:")
for row in range(8):
    for col in range(8):
        print("Q" if board[row] == col else ".", end=" ")
    print()

print("Conflicts:", conflicts(board))
print("\nState Improvement: At each step, Hill Climbing checks all neighbor moves and picks the")
print("one with the lowest attacking pairs (h), repeating until h = 0 (or restarts if stuck).")


# -----------------------------------------
# ALGORITHM:
# 1. Start the program and initialize the 8x8 chessboard as a list of 8 queen positions.
# 2. Generate an initial state (user-entered or random) with one queen per row.
# 3. Define a heuristic function conflicts(board) that counts attacking queen pairs.
# 4. Generate neighboring states by moving a queen to another column in its row.
# 5. Evaluate each neighboring state using conflicts(board) and select the one with minimum conflicts.
# 6. If the selected neighbor has fewer conflicts than the current state, update the current state.
# 7. Repeat until conflicts == 0 or no better neighbor exists (local minimum).
# 8. If stuck in a local minimum, perform a random restart until conflicts == 0.
# 9. Display the final 8x8 chessboard solution and stop.
# -----------------------------------------
