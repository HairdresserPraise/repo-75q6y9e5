"""Tests for src/data_utils.py."""

import pytest

from src.data_utils import (
    chunk,
    deep_merge,
    flatten,
    frequency,
    group_by,
    invert_dict,
    unique,
)

# --- flatten ---

class TestFlatten:
    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested_lists(self):
        assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]

    def test_strings_not_expanded(self):
        assert flatten(["ab", ["cd"]]) == ["ab", "cd"]

    def test_bytes_not_expanded(self):
        assert flatten([b"ab", [b"cd"]]) == [b"ab", b"cd"]

    def test_empty(self):
        assert flatten([]) == []

    def test_deeply_nested(self):
        assert flatten([[[[[1]]]]]) == [1]

    def test_mixed_types(self):
        assert flatten([1, "a", [2.5, [True]]]) == [1, "a", 2.5, True]

    def test_tuples(self):
        assert flatten([(1, 2), [3, (4, 5)]]) == [1, 2, 3, 4, 5]


# --- chunk ---

class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_size_larger_than_seq(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_seq(self):
        assert chunk([], 3) == []

    def test_invalid_size(self):
        with pytest.raises(ValueError, match="size must be positive"):
            chunk([1], 0)

    def test_string(self):
        assert chunk("abcde", 2) == ["ab", "cd", "e"]


# --- unique ---

class TestUnique:
    def test_duplicates_removed(self):
        assert unique([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert unique([]) == []

    def test_all_same(self):
        assert unique([7, 7, 7]) == [7]

    def test_strings(self):
        assert unique(["a", "b", "a"]) == ["a", "b"]


# --- deep_merge ---

class TestDeepMerge:
    def test_simple_merge(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested_merge(self):
        base = {"a": {"x": 1, "y": 2}}
        override = {"a": {"y": 3, "z": 4}}
        assert deep_merge(base, override) == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_non_dict_override(self):
        assert deep_merge({"a": {"x": 1}}, {"a": 5}) == {"a": 5}

    def test_empty_base(self):
        assert deep_merge({}, {"a": 1}) == {"a": 1}

    def test_empty_override(self):
        assert deep_merge({"a": 1}, {}) == {"a": 1}

    def test_does_not_mutate(self):
        base = {"a": {"x": 1}}
        deep_merge(base, {"a": {"y": 2}})
        assert base == {"a": {"x": 1}}


# --- invert_dict ---

class TestInvertDict:
    def test_basic(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}

    def test_duplicate_values_raises(self):
        with pytest.raises(ValueError, match="duplicate value"):
            invert_dict({"a": 1, "b": 1})


# --- group_by ---

class TestGroupBy:
    def test_basic(self):
        result = group_by([1, 2, 3, 4, 5], lambda x: x % 2)
        assert result == {1: [1, 3, 5], 0: [2, 4]}

    def test_strings_by_length(self):
        result = group_by(["hi", "hey", "yo", "sup"], len)
        assert result == {2: ["hi", "yo"], 3: ["hey", "sup"]}

    def test_empty(self):
        assert group_by([], lambda x: x) == {}


# --- frequency ---

class TestFrequency:
    def test_basic(self):
        assert frequency([1, 2, 2, 3, 3, 3]) == {1: 1, 2: 2, 3: 3}

    def test_empty(self):
        assert frequency([]) == {}

    def test_single_element(self):
        assert frequency(["a"]) == {"a": 1}

    def test_strings(self):
        assert frequency("abba") == {"a": 2, "b": 2}
