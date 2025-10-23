def unique_paths(m: int, n: int) -> int:
    """
    Calculates the number of unique paths from the top-left to the bottom-right
    of an m x n grid, moving only right or down.

    Args:
        m: The number of rows in the grid.
        n: The number of columns in the grid.

    Returns:
        The number of unique paths.
    """
    # To reach the bottom-right cell (m-1, n-1) from top-left (0,0),
    # one must make exactly (m-1) 'down' moves and (n-1) 'right' moves.
    # The total number of moves will be (m-1) + (n-1).

    # This is a combinatorial problem: we need to choose (m-1) positions for 'down' moves
    # out of a total of (m-1) + (n-1) moves, or (n-1) positions for 'right' moves.
    # The number of unique paths is given by the binomial coefficient C(total_steps, down_moves)
    # or C(total_steps, right_moves).

    # Number of down moves needed
    down_moves = m - 1
    # Number of right moves needed
    right_moves = n - 1

    # Total number of steps
    total_steps = down_moves + right_moves

    # Calculate C(total_steps, k), where k is the smaller of down_moves and right_moves
    # (due to the symmetry C(N, K) = C(N, N-K), we choose the smaller K to minimize iterations).
    k = min(down_moves, right_moves)

    # Calculate the binomial coefficient C(total_steps, k)
    # using the formula: C(N, K) = (N * (N-1) * ... * (N-K+1)) / (K * (K-1) * ... * 1)
    res = 1
    for i in range(k):
        res = res * (total_steps - i) // (i + 1)
    
    return res
