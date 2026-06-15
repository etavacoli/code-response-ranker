def is_valid_parentheses(s):
    # Only counts opens vs closes. It never checks that a closing bracket
    # matches the most recent opening bracket, so "([)]" passes incorrectly
    # and ")(" passes because the running count returns to zero.
    count = 0

    for ch in s:
        if ch in "([{":
            count += 1
        elif ch in ")]}":
            count -= 1

    return count == 0
