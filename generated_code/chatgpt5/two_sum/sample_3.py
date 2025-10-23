def two_sum(nums: list[int], target: int) -> tuple[int, int]:
            # Buggy: returns values not indices
            for a in nums:
                b = target - a
                if b in nums and b != a:
                    return (a, b)
            raise ValueError('no solution')
