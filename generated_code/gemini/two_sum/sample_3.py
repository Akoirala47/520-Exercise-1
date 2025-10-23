def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    n = len(nums)
    # Iterate through each element with index i
    for i in range(n - 1):
        # Iterate through elements with index j, starting from i+1 to ensure i < j
        for j in range(i + 1, n):
            # Check if the sum of elements at indices i and j equals the target
            if nums[i] + nums[j] == target:
                # If a pair is found, return their indices as a tuple
                # This naturally returns the first pair in lexicographical order (i, j)
                return (i, j)
    # According to problem constraints, a solution is expected to always be found.
    # If no solution were guaranteed, additional handling (e.g., raising an error)
    # would be necessary here, but the signature implies a pair will always be returned.
