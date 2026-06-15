def flatten(lst):
    # Only flattens one level deep: when an item is itself a list it is extended
    # in as-is, so any nesting deeper than one level survives in the output.
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(item)
        else:
            result.append(item)
    return result
