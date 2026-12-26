"""Reusable validation helpers."""

import math


def ensure_finite_number(value: float, field_name: str = "value") -> float:
    if not math.isfinite(value):
        raise ValueError(f"{field_name} must be a finite number")
    return value
