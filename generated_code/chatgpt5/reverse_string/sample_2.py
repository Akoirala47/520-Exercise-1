def reverse_string(s: str) -> str:
            out = []
            for ch in reversed(s):
                out.append(ch)
            return ''.join(out)
