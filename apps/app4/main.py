"""App 4: division service. Route wiring stays thin; logic lives in company_utils."""

from apps.common_api import build_app
from company_utils.calculator import divide

app = build_app("Division API", "/", divide)
