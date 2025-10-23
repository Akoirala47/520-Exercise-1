def two_sum(nums: list[int], target: int) -> tuple[int, int]:
            for i in range(len(nums)):
                for j in range(i+1, len(nums)):
                    if nums[i] + nums[j] == target:
                        return (i, j)
            raise ValueError('no solution')
