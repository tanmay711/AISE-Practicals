"""
Practical 5: Hill Climbing Algorithm (8-Queens Problem)
Solves the 8-Queens problem using Steepest-Ascent Hill Climbing with random restarts,
shows how the heuristic (number of attacking queen pairs) improves step by step,
and displays the final 8x8 chessboard solution.
"""

import random


def count_attacking_pairs(board):
    """
    Calculate the heuristic h(state): number of pairs of queens attacking each other.
    board[col] = row (0 to 7), so no two queens share the same column.
    Two queens attack each other if they are in the same row or same diagonal.
    """
    attacks = 0
    n = len(board)
    for col1 in range(n):
        for col2 in range(col1 + 1, n):
            same_row = board[col1] == board[col2]
            same_diagonal = abs(board[col1] - board[col2]) == abs(col1 - col2)
            if same_row or same_diagonal:
                attacks += 1
    return attacks


def get_best_neighbor(board):
    """
    Generate all single-queen column moves and return the neighbor state
    with the lowest number of attacking pairs (steepest descent on conflicts).
    """
    n = len(board)
    best_board = list(board)
    best_h = count_attacking_pairs(board)

    for col in range(n):
        original_row = board[col]
        for row in range(n):
            if row == original_row:
                continue
            candidate = list(board)
            candidate[col] = row
            candidate_h = count_attacking_pairs(candidate)
            if candidate_h < best_h:
                best_h = candidate_h
                best_board = candidate

    return best_board, best_h


def hill_climbing_single_run(initial_board, verbose=True):
    """Run Hill Climbing from an initial board until a solution or local optimum is reached."""
    current = list(initial_board)
    current_h = count_attacking_pairs(current)
    step = 0

    if verbose:
        print(f"  Initial State: {current} | Attacking Pairs (h) = {current_h}")

    while current_h > 0:
        neighbor, neighbor_h = get_best_neighbor(current)

        # Stop if no neighbor strictly reduces the number of attacking pairs
        if neighbor_h >= current_h:
            if verbose:
                print(f"  Local optimum reached at step {step} with h = {current_h} (no better neighbor).")
            break

        step += 1
        current = neighbor
        current_h = neighbor_h
        if verbose:
            print(f"  Step {step:2d}      : {current} | Attacking Pairs (h) = {current_h}")

    return current, current_h


def solve_8_queens_with_restarts(initial_board=None, max_restarts=100):
    """
    Solve 8-Queens using Hill Climbing.
    If the initial state reaches a local minimum (h > 0), perform random restarts
    until a global optimum (h == 0) is found.
    """
    if initial_board is not None:
        print("\n--- Hill Climbing Trace (Attempt 1: User/Initial State) ---")
        board, h = hill_climbing_single_run(initial_board, verbose=True)
        if h == 0:
            return board, 1
        print("\nNote: Initial state got stuck in a local minimum. Applying random restarts...")
        start_attempt = 2
    else:
        start_attempt = 1

    for attempt in range(start_attempt, max_restarts + 1):
        random_board = [random.randint(0, 7) for _ in range(8)]
        if attempt == 1:
            print("\n--- Hill Climbing Trace (Attempt 1: Random Board) ---")
        # Show detailed trace on the first attempt or the winning attempt
        board, h = hill_climbing_single_run(random_board, verbose=(attempt == 1))
        if h == 0:
            if attempt > 1:
                print(f"\n--- Winning Hill Climbing Trace (Random Restart Attempt {attempt}) ---")
                hill_climbing_single_run(random_board, verbose=True)
            return board, attempt

    return board, max_restarts


def display_chessboard(board):
    """Print an 8x8 chessboard with 'Q' for queens and '.' for empty squares."""
    n = len(board)
    print("\n    " + " ".join(str(c) for c in range(n)))
    print("  +" + "--" * n + "+")
    for row in range(n):
        row_cells = ["Q" if board[col] == row else "." for col in range(n)]
        print(f"{row} | " + " ".join(row_cells) + "|")
    print("  +" + "--" * n + "+")


def main():
    print("=== Hill Climbing Algorithm: 8-Queens Problem ===")
    print("1. Start from a Random 8-Queens Board")
    print("2. Enter Custom Initial Row Positions (8 integers from 0 to 7)")
    choice = input("Choose an option (1/2): ").strip()

    initial_board = None
    if choice == "2":
        while True:
            raw = input("Enter 8 row indices (0-7) separated by spaces (e.g., 0 4 7 5 2 6 1 3): ").strip()
            parts = raw.split()
            if len(parts) == 8 and all(p.isdigit() and 0 <= int(p) <= 7 for p in parts):
                initial_board = [int(p) for p in parts]
                break
            print("Invalid input. Enter exactly 8 integers between 0 and 7.")

    solution, attempts = solve_8_queens_with_restarts(initial_board)
    final_attacks = count_attacking_pairs(solution)

    print("\n--- Final 8-Queens Solution ---")
    print("Queen Row per Column :", solution)
    print("Attacking Queen Pairs:", final_attacks)
    print("Total Attempts Used  :", attempts)
    display_chessboard(solution)

    print("\nHow Hill Climbing Improves the State:")
    print("- Each state is evaluated using heuristic h = number of attacking queen pairs.")
    print("- At every step, the algorithm checks all 56 possible single-column moves (neighbors).")
    print("- It selects the neighbor that gives the greatest reduction in attacking pairs (h).")
    print("- Repeating this greedy improvement moves the board toward h = 0 (no conflicts).")
    print("- If a local minimum blocks progress, random restart picks a fresh board and repeats.")


if __name__ == "__main__":
    main()


# -----------------------------------------
# ALGORITHM:
# 1. Start the program.
# 2. Represent the 8-Queens board as a list of 8 integers, where index = column and value = row (0 to 7).
# 3. Generate an initial state (random or user-provided) and calculate its heuristic h:
#    the total number of attacking queen pairs (same row or same diagonal).
# 4. Repeat while h > 0:
#    a. Generate all neighbor states by moving one queen at a time to another row in its column.
#    b. Find the neighbor state with the minimum heuristic value (best_h).
#    c. If best_h < current h, move to that neighbor state (current = neighbor, h = best_h).
#    d. Otherwise, a local minimum is reached; stop the current climb.
# 5. If h > 0 after stopping, perform a random restart with a new random board and repeat Step 4
#    until a solution with h = 0 is found.
# 6. Display the step-by-step heuristic improvement and the final 8x8 chessboard solution.
# 7. Stop.
# -----------------------------------------
