def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    n = len(nums)
    # Iterate through each element with index i
    for i in range(n - 1):
        # Iterate through the remaining elements starting from i+1 with index j
        for j in range(i + 1, n):
            # Check if the sum of elements at indices i and j equals the target
            if nums[i] + nums[j] == target:
                # If a pair is found, return their indices as a tuple
                # This ensures i < j and, due to the nested loop structure,
                # the first pair found will be the first in lexicographic order.
                return (i, j)
    
    # According to typical problem constraints for "Two Sum Indices",
    # it's implied that a solution always exists. If a solution might not exist,
    # the return type or behavior for that case would need to be specified.
    # In this context, the function is expected to always find and return a pair.
