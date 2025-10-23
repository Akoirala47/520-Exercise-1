def flatten_list(lst: list) -> list:
    """
    Flattens a list that may contain nested lists (one level deep) into a single list of elements.

    Args:
        lst: The input list, which may contain elements or other lists.

    Returns:
        A new list with one level of nesting removed.
    """
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(item)
        else:
            result.append(item)
    return result
