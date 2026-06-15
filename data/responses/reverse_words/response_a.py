def reverse_words(s):
    # Splits on a single space instead of using str.split(), so runs of extra
    # spaces become empty-string "words" that survive into the output. Leading,
    # trailing, and internal extra whitespace are not collapsed.
    words = s.split(" ")
    return " ".join(reversed(words))
