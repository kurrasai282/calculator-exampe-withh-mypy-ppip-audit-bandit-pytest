"""Core calculation functions. This module contains business logic only."""

import math


def _check_numbers(a: float, b: float) -> None:
    """Internal helper: reject NaN and infinity."""
    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Inputs must be finite numbers")


def add(a: float, b: float) -> float:
    _check_numbers(a, b)
    return a + b


def subtract(a: float, b: float) -> float:
    _check_numbers(a, b)
    return a - b


def multiply(a: float, b: float) -> float:
    _check_numbers(a, b)
    return a * b


def divide(a: float, b: float) -> float:
    _check_numbers(a, b)
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b
