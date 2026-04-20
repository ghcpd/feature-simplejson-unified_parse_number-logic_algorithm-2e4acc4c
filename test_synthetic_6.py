"""Test that JSONDecoder accepts non-integer boolean-like objects for the
strict parameter without raising TypeError.
"""
import simplejson
from simplejson import decoder


class BadBool:
    """A boolean-like class that raises TypeError when interpreted as int."""
    def __bool__(self):
        return True


def test_decode_with_non_integer_bool_strict():
    """Regression test: JSONDecoder.decode should accept non-integer
    boolean-like objects as the strict parameter.

    Previously this worked because the C scanner handled the strict
    parameter internally. A regression caused the pure-Python scanner
    to be used unconditionally, and it passes strict directly to the
    C scanstring which requires an integer-compatible type.
    """
    bad_true = BadBool()
    value = '"test"'
    result = decoder.JSONDecoder(strict=bad_true).decode(value)
    assert result == "test"
