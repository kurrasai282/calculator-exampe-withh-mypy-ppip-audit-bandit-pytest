"""App 2: subtraction service. Route wiring stays thin; logic lives in company_utils."""

from apps.common_api import build_app
from company_utils.calculator import subtract

app = build_app("Subtraction API", "-", subtract)
