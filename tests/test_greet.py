import unittest
from src.greet import (
    count_vowels,
    count_words,
    farewell,
    greet,
    initials,
    is_palindrome,
    reverse_words,
    shout,
    title_case,
    truncate,
    whisper,
)


class Greet(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_greet_rejects_empty_name(self):
        with self.assertRaises(ValueError) as ctx:
            greet("")
        self.assertEqual(str(ctx.exception), "name must not be empty")

    def test_greet_interpolates_whitespace_only_name_unchanged(self):
        self.assertEqual(greet("   "), "Hello,    !")

    def test_greet_rejects_none_name(self):
        with self.assertRaises(ValueError) as ctx:
            greet(None)
        self.assertEqual(str(ctx.exception), "name must not be empty")


class Farewell(unittest.TestCase):
    def test_farewell(self):
        self.assertEqual(farewell("Ada"), "Goodbye, Ada!")

    def test_farewell_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            farewell("")


class Shout(unittest.TestCase):
    def test_shout_returns_uppercase_greeting(self):
        self.assertEqual(shout("Ada"), "HELLO, ADA!")

    def test_shout_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            shout("")


class Whisper(unittest.TestCase):
    def test_whisper_returns_lowercase_greeting_with_ellipsis(self):
        self.assertEqual(whisper("Ada"), "hello, ada...")

    def test_whisper_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            whisper("")

    def test_whisper_rejects_whitespace_only_name(self):
        with self.assertRaises(ValueError):
            whisper("   \t\n")


class CountWords(unittest.TestCase):
    def test_counts_whitespace_separated_words(self):
        self.assertEqual(count_words("a b  c"), 3)

    def test_empty_string_has_zero_words(self):
        self.assertEqual(count_words(""), 0)

    def test_space_only_string_has_zero_words(self):
        self.assertEqual(count_words("   "), 0)

    def test_rejects_non_string_text(self):
        with self.assertRaises(TypeError) as ctx:
            count_words(123)
        self.assertEqual(str(ctx.exception), "text must be a string")

        with self.assertRaises(TypeError) as ctx:
            count_words(None)
        self.assertEqual(str(ctx.exception), "text must be a string")


class CountVowels(unittest.TestCase):
    def test_counts_vowels_case_insensitively(self):
        self.assertEqual(count_vowels("Hello"), 2)

    def test_empty_string_has_zero_vowels(self):
        self.assertEqual(count_vowels(""), 0)

    def test_rejects_non_string_text(self):
        with self.assertRaises(TypeError) as ctx:
            count_vowels(123)
        self.assertEqual(str(ctx.exception), "text must be a string")


class ReverseWords(unittest.TestCase):
    def test_reverses_word_order(self):
        self.assertEqual(reverse_words("hello world"), "world hello")

    def test_collapses_leading_trailing_and_repeated_whitespace(self):
        self.assertEqual(reverse_words("  hello   world  "), "world hello")

    def test_empty_string_returns_empty_string(self):
        self.assertEqual(reverse_words(""), "")

    def test_whitespace_only_string_returns_empty_string(self):
        self.assertEqual(reverse_words("   "), "")

    def test_rejects_non_string_text(self):
        with self.assertRaises(TypeError) as ctx:
            reverse_words(123)
        self.assertEqual(str(ctx.exception), "text must be a string")


class IsPalindrome(unittest.TestCase):
    def test_panama_phrase_is_palindrome(self):
        self.assertIs(is_palindrome("A man, a plan, a canal: Panama"), True)

    def test_plain_word_is_not_palindrome(self):
        self.assertIs(is_palindrome("hello"), False)

    def test_ignores_case_spaces_and_punctuation(self):
        self.assertIs(is_palindrome("No lemon, no melon!"), True)

    def test_empty_string_is_palindrome(self):
        self.assertIs(is_palindrome(""), True)

    def test_string_without_letters_or_digits_is_palindrome(self):
        self.assertIs(is_palindrome("!?., "), True)

    def test_rejects_non_string_text(self):
        with self.assertRaises(TypeError) as ctx:
            is_palindrome(123)
        self.assertEqual(str(ctx.exception), "text must be a string")


class Truncate(unittest.TestCase):
    def test_returns_text_unchanged_when_text_fits_width(self):
        self.assertEqual(truncate("Hi", 8), "Hi")

    def test_returns_text_unchanged_when_text_length_equals_width(self):
        self.assertEqual(truncate("12345678", 8), "12345678")

    def test_truncates_long_text_with_ellipsis(self):
        self.assertEqual(truncate("Hello, world", 8), "Hello...")

    def test_rejects_width_below_four(self):
        with self.assertRaises(ValueError):
            truncate("Hello, world", 3)

    def test_rejects_non_string_text(self):
        with self.assertRaises(TypeError) as ctx:
            truncate(123, 8)
        self.assertEqual(str(ctx.exception), "text must be a string")


class Initials(unittest.TestCase):
    def test_returns_first_letter_of_each_word_upper_cased(self):
        self.assertEqual(initials("ada lovelace"), "AL")

    def test_uses_only_first_character_and_upper_cases_result(self):
        self.assertEqual(initials("GRACE hopper"), "GH")

    def test_collapses_leading_trailing_and_repeated_whitespace(self):
        self.assertEqual(initials("  ada   lovelace  "), "AL")

    def test_empty_string_returns_empty_string(self):
        self.assertEqual(initials(""), "")

    def test_whitespace_only_string_returns_empty_string(self):
        self.assertEqual(initials("   "), "")

    def test_rejects_non_string_name(self):
        with self.assertRaises(TypeError) as ctx:
            initials(123)
        self.assertEqual(str(ctx.exception), "name must be a string")


class TitleCase(unittest.TestCase):
    def test_upper_cases_first_letter_and_lowers_rest_of_each_word(self):
        self.assertEqual(title_case("hello  wORLD"), "Hello World")

    def test_empty_string_returns_empty_string(self):
        self.assertEqual(title_case(""), "")

    def test_rejects_non_string_text(self):
        with self.assertRaises(TypeError) as ctx:
            title_case(123)
        self.assertEqual(str(ctx.exception), "text must be a string")


if __name__ == "__main__":
    unittest.main()
