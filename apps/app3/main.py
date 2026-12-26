"""App 3: multiplication service. Route wiring stays thin; logic lives in company_utils."""

from apps.common_api import build_app
from company_utils.calculator import multiply

app = build_app("Multiplication API", "*", multiply)
