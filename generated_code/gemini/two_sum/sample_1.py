def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):  # Ensures i < j
            if nums[i] + nums[j] == target:
                return (i, j)
