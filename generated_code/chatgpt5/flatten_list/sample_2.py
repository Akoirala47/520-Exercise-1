def flatten_list(lst: list) -> list:
            # Buggy: fully flattens arbitrarily nested lists
            out = []
            def walk(x):
                if isinstance(x, list):
                    for y in x:
                        walk(y)
                else:
                    out.append(x)
            walk(lst)
            return out
