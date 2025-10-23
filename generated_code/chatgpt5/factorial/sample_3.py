def factorial(n: int) -> int:
            if n < 0:
                raise ValueError('n must be non-negative')
            res = 1
            i = 1
            while i <= n:
                res *= i
                i += 1
            return res
