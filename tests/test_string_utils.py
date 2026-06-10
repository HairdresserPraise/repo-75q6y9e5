"""Tests for src/string_utils.py."""

import pytest

from src.string_utils import (
    camel_to_snake,
    is_palindrome,
    reverse,
    slugify,
    snake_to_camel,
    truncate,
    word_count,
    wrap,
)

# --- reverse ---

class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_single_char(self):
        assert reverse("x") == "x"

    def test_palindrome(self):
        assert reverse("aba") == "aba"


# --- is_palindrome ---

class TestIsPalindrome:
    def test_simple(self):
        assert is_palindrome("racecar") is True

    def test_mixed_case(self):
        assert is_palindrome("RaceCar") is True

    def test_with_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty(self):
        assert is_palindrome("") is True


# --- truncate ---

class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncated(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_max_length_shorter_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="~") == "hello wo~"

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="max_length must be non-negative"):
            truncate("hi", -1)


# --- slugify ---

class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("  hello   world  ") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world") == "hello-world"


# --- word_count ---

class TestWordCount:
    def test_basic(self):
        assert word_count("hello world") == 2

    def test_empty(self):
        assert word_count("") == 0

    def test_whitespace_only(self):
        assert word_count("   ") == 0

    def test_single_word(self):
        assert word_count("hello") == 1

    def test_extra_spaces(self):
        assert word_count("  one  two  three  ") == 3


# --- camel_to_snake ---

class TestCamelToSnake:
    def test_camel(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_acronym(self):
        assert camel_to_snake("getHTTPResponse") == "get_http_response"

    def test_single_word(self):
        assert camel_to_snake("word") == "word"


# --- snake_to_camel ---

class TestSnakeToCamel:
    def test_camel(self):
        assert snake_to_camel("snake_case") == "snakeCase"

    def test_pascal(self):
        assert snake_to_camel("snake_case", pascal=True) == "SnakeCase"

    def test_single_word(self):
        assert snake_to_camel("word") == "word"

    def test_multiple_parts(self):
        assert snake_to_camel("a_b_c") == "aBC"


# --- wrap ---

class TestWrap:
    def test_basic(self):
        result = wrap("hello world foo bar", width=11)
        assert result == ["hello world", "foo bar"]

    def test_long_word(self):
        result = wrap("superlongword", width=5)
        assert result == ["superlongword"]

    def test_empty(self):
        assert wrap("") == []

    def test_invalid_width(self):
        with pytest.raises(ValueError, match="width must be positive"):
            wrap("hello", width=0)

    def test_single_word(self):
        assert wrap("hello", width=10) == ["hello"]
