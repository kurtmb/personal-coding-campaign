"""Tests for the temperature converter.

Run:  cd challenges/bug_01 && ../../.venv/bin/python -m pytest
These FAIL until you fix the bug in temperature.py. That's the whole point.
"""

from temperature import celsius_to_fahrenheit, fahrenheit_to_celsius


def test_freezing_point():
    assert celsius_to_fahrenheit(0) == 32


def test_boiling_point():
    assert celsius_to_fahrenheit(100) == 212


def test_round_trip():
    # Converting there and back should return the original value.
    assert round(fahrenheit_to_celsius(celsius_to_fahrenheit(37))) == 37
