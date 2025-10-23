def unique_paths(m: int, n: int) -> int:
            # Buggy: off-by-one
            if m <= 0 or n <= 0:
                raise ValueError('m,n must be positive')
            return (m*n)
