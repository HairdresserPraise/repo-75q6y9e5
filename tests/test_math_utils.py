"""Tests for src/math_utils.py."""

import pytest

from src.math_utils import (
    clamp,
    factorial,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
    standard_deviation,
)

# --- mean ---

class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3]) == 2.0

    def test_single(self):
        assert mean([5]) == 5.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="at least one value"):
            mean([])


# --- median ---

class TestMedian:
    def test_odd(self):
        assert median([3, 1, 2]) == 2

    def test_even(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([7]) == 7

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="at least one value"):
            median([])

    def test_already_sorted(self):
        assert median([10, 20, 30]) == 20


# --- standard_deviation ---

class TestStandardDeviation:
    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert round(result, 4) == 2.0

    def test_identical_values(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_too_few_raises(self):
        with pytest.raises(ValueError, match="at least two values"):
            standard_deviation([1])


# --- clamp ---

class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below(self):
        assert clamp(-1, 0, 10) == 0

    def test_above(self):
        assert clamp(15, 0, 10) == 10

    def test_at_boundaries(self):
        assert clamp(0, 0, 10) == 0
        assert clamp(10, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError, match="low must be <= high"):
            clamp(5, 10, 0)


# --- factorial ---

class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative integer"):
            factorial(-1)

    def test_float_raises(self):
        with pytest.raises(ValueError, match="non-negative integer"):
            factorial(3.5)  # type: ignore[arg-type]


# --- gcd ---

class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(13, 7) == 1

    def test_one_zero(self):
        assert gcd(5, 0) == 5

    def test_both_zero(self):
        assert gcd(0, 0) == 0

    def test_negatives(self):
        assert gcd(-12, 8) == 4


# --- lcm ---

class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_one_zero(self):
        assert lcm(0, 5) == 0

    def test_same(self):
        assert lcm(7, 7) == 7

    def test_coprime(self):
        assert lcm(3, 5) == 15


# --- is_prime ---

class TestIsPrime:
    def test_small_primes(self):
        for p in [2, 3, 5, 7, 11, 13]:
            assert is_prime(p) is True

    def test_non_primes(self):
        for n in [0, 1, 4, 6, 8, 9, 10]:
            assert is_prime(n) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_negative(self):
        assert is_prime(-3) is False

    def test_even_composite(self):
        assert is_prime(100) is False

    def test_divisible_by_3(self):
        assert is_prime(15) is False

    def test_composite_via_loop(self):
        assert is_prime(25) is False
        assert is_prime(49) is False
