def flatten_list(lst: list) -> list:
    """
    Flattens a list that may contain nested lists (one level deep) into a single list of elements.

    Args:
        lst: The input list, potentially containing nested lists.

    Returns:
        A new list with one level of nesting removed.
    """
    flattened_result = []
    for item in lst:
        if isinstance(item, list):
            flattened_result.extend(item)
        else:
            flattened_result.append(item)
    return flattened_result
