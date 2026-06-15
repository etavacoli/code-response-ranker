def reverse_words(s):
    # str.split() with no arguments collapses any run of whitespace and drops
    # leading/trailing whitespace automatically.
    return " ".join(reversed(s.split()))
