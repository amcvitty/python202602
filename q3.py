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


import unittest


class TestCountWords(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(
            count_words("the cat sat on the mat"),
            {"the": 2, "cat": 1, "sat": 1, "on": 1, "mat": 1},
        )

    def test_case_insensitive(self):
        self.assertEqual(count_words("Hello hello HELLO"), {"hello": 3})

    def test_punctuation(self):
        self.assertEqual(count_words("Hello, hello!"), {"hello": 2})

    def test_empty_string(self):
        self.assertEqual(count_words(""), {})

    def test_single_word(self):
        self.assertEqual(count_words("python"), {"python": 1})

    def test_mixed(self):
        result = count_words("To be, or not to be.")
        self.assertEqual(result["to"], 2)
        self.assertEqual(result["be"], 2)
        self.assertEqual(result["or"], 1)
        self.assertEqual(result["not"], 1)

    def test_longer_sentence(self):
        result = count_words(
            "she sells sea shells by the sea shore and the shells she sells are surely sea shells"
        )
        self.assertEqual(result["sea"], 3)
        self.assertEqual(result["shells"], 3)
        self.assertEqual(result["she"], 2)
        self.assertEqual(result["sells"], 2)
        self.assertEqual(result["the"], 2)


if __name__ == "__main__":
    unittest.main()
