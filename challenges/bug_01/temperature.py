"""A tiny temperature converter — with one deliberate bug for you to find.

This file is isolated from the Japanese app. Breaking or fixing it here changes
nothing about the main application.
"""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit.

    The correct formula is:  F = C * 9/5 + 32

    There is a bug below. The freezing point of water (0 °C) should be 32 °F,
    and boiling (100 °C) should be 212 °F. Right now it doesn't.
    """
    return celsius * 9 / 5  # BUG: something is missing from the formula


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius. (This one is correct — use it to compare.)"""
    return (fahrenheit - 32) * 5 / 9
