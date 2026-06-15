def is_palindrome(s):
    # Lowercases but never strips non-alphanumeric characters, so spaces and
    # punctuation are compared too. Real palindromes like
    # "A man, a plan, a canal: Panama" are rejected.
    s = s.lower()
    return s == s[::-1]
