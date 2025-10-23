def unique_paths(m: int, n: int) -> int:
    # Combinatorial approach:
    # To reach the bottom-right cell from the top-left, we must make a total of
    # (m - 1) 'down' moves and (n - 1) 'right' moves.
    # The total number of moves will be (m - 1) + (n - 1) = m + n - 2.
    # The problem then reduces to finding the number of ways to choose
    # (m - 1) positions for 'down' moves (or (n - 1) positions for 'right' moves)
    # out of the total (m + n - 2) moves.
    # This is a binomial coefficient C(N, K), where:
    # N = m + n - 2 (total number of steps)
    # K = m - 1     (number of 'down' steps)
    # Alternatively, K could be n - 1, as C(N, K) = C(N, N-K).
    # We choose the smaller of (m - 1) and (n - 1) for K to minimize calculations.

    # Calculate N = total steps
    N = m + n - 2
    
    # Calculate K = number of down steps (or right steps), choosing the smaller one
    K = min(m - 1, n - 1)

    # Calculate C(N, K) iteratively:
    # C(N, K) = (N * (N-1) * ... * (N-K+1)) / (K * (K-1) * ... * 1)
    # This method avoids computing large factorials directly, which can lead to
    # overflow or precision issues, and performs integer division at each step
    # to maintain accuracy and prevent large intermediate numbers.
    
    result = 1
    for i in range(K):
        result = result * (N - i) // (i + 1)
        
    return result
