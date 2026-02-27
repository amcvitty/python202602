# Q3: String Parsing – Word Frequency Counter
#
# Task: Implement count_words(s) which takes a string and returns a
# dictionary mapping each word to how many times it appears.
#
# Requirements:
#   - Case-insensitive: "Hello" and "hello" count as the same word
#   - Strip punctuation from words: "hello," and "hello" are the same
#   - Return an empty dict for an empty string
#
# Examples:
#   count_words("Hello, hello!")          → {"hello": 2}
#   count_words("the cat sat on the mat") → {"the": 2, "cat": 1, "sat": 1,
#                                             "on": 1, "mat": 1}


def count_words(s: str) -> dict:
    # Implement
    if not s:
        return {}

    import string

    words = s.lower().split()

    word_count = {}
    for word in words:
        clean_word = word.strip(string.punctuation)
        if clean_word:
            word_count[clean_word] = word_count.get(clean_word, 0) + 1

    return word_count
