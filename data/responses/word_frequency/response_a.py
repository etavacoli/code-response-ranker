def word_frequency(text):
    # Lowercases correctly but splits on whitespace only, so punctuation stays
    # attached to words ("dog." vs "dog", "wait!" vs "wait"). The counts are
    # therefore wrong whenever punctuation touches a word.
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts
