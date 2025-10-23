def flatten_list(lst: list) -> list:
    """
    Flattens a list that may contain nested lists (one level deep) into a single list of elements.

    Args:
        lst: The input list, which may contain nested lists.

    Returns:
        A new list with all elements flattened into a single level.
    """
    flat_list = []
    for item in lst:
        if isinstance(item, list):
            flat_list.extend(item)
        else:
            flat_list.append(item)
    return flat_list
