def two_sum(nums: list[int], target: int) -> tuple[int, int]:
        seen = {}
        for j, x in enumerate(nums):
            need = target - x
            if need in seen:
                i = seen[need]
                return (i, j) if i < j else (j, i)
            if x not in seen:
                seen[x] = j
        raise ValueError('no solution')
