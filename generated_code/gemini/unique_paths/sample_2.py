def unique_paths(m: int, n: int) -> int:
    if m == 1 or n == 1:
        return 1

    # The problem can be rephrased as finding the number of ways to choose
    # (m-1) down moves out of a total of (m-1) + (n-1) moves.
    # Total moves = (m - 1) + (n - 1) = m + n - 2
    # This is a combination problem: C(total_moves, down_moves)
    # or C(total_moves, right_moves).
    # C(N, K) = N! / (K! * (N-K)!)

    # Let N = total_moves and K be the smaller of (m-1) and (n-1)
    # to optimize the calculation C(N, K) = (N * (N-1) * ... * (N-K+1)) / (K * (K-1) * ... * 1)
    
    N = m + n - 2
    K = min(m - 1, n - 1)

    result = 1
    for i in range(K):
        result = result * (N - i) // (i + 1)
        
    return result
