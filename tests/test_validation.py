"""Tests for src/validation.py."""


from src.validation import (
    is_email,
    is_hex_color,
    is_in_range,
    is_ipv4,
    is_iso_date,
    is_strong_password,
    is_url,
    sanitize_html,
)

# --- is_email ---

class TestIsEmail:
    def test_valid(self):
        assert is_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_email("first.last@example.co.uk") is True

    def test_valid_with_plus(self):
        assert is_email("user+tag@example.com") is True

    def test_missing_at(self):
        assert is_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_email("user@") is False

    def test_empty(self):
        assert is_email("") is False

    def test_spaces(self):
        assert is_email("user @example.com") is False


# --- is_url ---

class TestIsUrl:
    def test_http(self):
        assert is_url("http://example.com") is True

    def test_https(self):
        assert is_url("https://example.com/path?q=1") is True

    def test_no_scheme(self):
        assert is_url("example.com") is False

    def test_ftp(self):
        assert is_url("ftp://example.com") is False

    def test_empty(self):
        assert is_url("") is False


# --- is_ipv4 ---

class TestIsIpv4:
    def test_valid(self):
        assert is_ipv4("192.168.1.1") is True

    def test_localhost(self):
        assert is_ipv4("127.0.0.1") is True

    def test_zeros(self):
        assert is_ipv4("0.0.0.0") is True

    def test_max(self):
        assert is_ipv4("255.255.255.255") is True

    def test_out_of_range(self):
        assert is_ipv4("256.0.0.1") is False

    def test_too_few_octets(self):
        assert is_ipv4("1.2.3") is False

    def test_leading_zero(self):
        assert is_ipv4("01.02.03.04") is False

    def test_non_numeric(self):
        assert is_ipv4("a.b.c.d") is False

    def test_empty(self):
        assert is_ipv4("") is False


# --- is_hex_color ---

class TestIsHexColor:
    def test_six_digit(self):
        assert is_hex_color("#ff00aa") is True

    def test_three_digit(self):
        assert is_hex_color("#f0a") is True

    def test_uppercase(self):
        assert is_hex_color("#FF00AA") is True

    def test_no_hash(self):
        assert is_hex_color("ff00aa") is False

    def test_wrong_length(self):
        assert is_hex_color("#ff00a") is False

    def test_invalid_char(self):
        assert is_hex_color("#gggggg") is False


# --- is_strong_password ---

class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Aa1!") is False

    def test_no_upper(self):
        assert is_strong_password("strong1!pass") is False

    def test_no_lower(self):
        assert is_strong_password("STRONG1!PASS") is False

    def test_no_digit(self):
        assert is_strong_password("Strong!Pass") is False

    def test_no_special(self):
        assert is_strong_password("Str0ngPass") is False

    def test_custom_min_length(self):
        assert is_strong_password("A1!a", min_length=4) is True

    def test_disable_requirements(self):
        assert is_strong_password(
            "lowercase",
            require_upper=False,
            require_digit=False,
            require_special=False,
        ) is True


# --- is_in_range ---

class TestIsInRange:
    def test_within_inclusive(self):
        assert is_in_range(5, 1, 10) is True

    def test_at_boundary_inclusive(self):
        assert is_in_range(1, 1, 10) is True
        assert is_in_range(10, 1, 10) is True

    def test_outside(self):
        assert is_in_range(0, 1, 10) is False
        assert is_in_range(11, 1, 10) is False

    def test_exclusive(self):
        assert is_in_range(1, 1, 10, inclusive=False) is False
        assert is_in_range(10, 1, 10, inclusive=False) is False
        assert is_in_range(5, 1, 10, inclusive=False) is True

    def test_no_low(self):
        assert is_in_range(-999, high=10) is True

    def test_no_high(self):
        assert is_in_range(999, low=0) is True

    def test_no_bounds(self):
        assert is_in_range(42) is True


# --- sanitize_html ---

class TestSanitizeHtml:
    def test_strip_tags(self):
        assert sanitize_html("<b>bold</b>") == "bold"

    def test_nested_tags(self):
        assert sanitize_html("<div><p>hello</p></div>") == "hello"

    def test_no_tags(self):
        assert sanitize_html("plain text") == "plain text"

    def test_empty(self):
        assert sanitize_html("") == ""

    def test_self_closing(self):
        assert sanitize_html("a<br/>b") == "ab"


# --- is_iso_date ---

class TestIsIsoDate:
    def test_valid(self):
        assert is_iso_date("2024-01-15") is True

    def test_leap_year(self):
        assert is_iso_date("2024-02-29") is True

    def test_non_leap_year(self):
        assert is_iso_date("2023-02-29") is False

    def test_invalid_month(self):
        assert is_iso_date("2024-13-01") is False

    def test_invalid_day(self):
        assert is_iso_date("2024-01-32") is False

    def test_wrong_format(self):
        assert is_iso_date("01-15-2024") is False

    def test_month_zero(self):
        assert is_iso_date("2024-00-15") is False

    def test_day_zero(self):
        assert is_iso_date("2024-01-00") is False

    def test_century_non_leap(self):
        assert is_iso_date("1900-02-29") is False

    def test_400_year_leap(self):
        assert is_iso_date("2000-02-29") is True
