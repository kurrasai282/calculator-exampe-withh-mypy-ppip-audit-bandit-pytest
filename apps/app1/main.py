"""Main entry point for FastAPI App 1."""
from company_utils.calculator import add
from apps.common_api import build_app

app = build_app("Addition API", "+", add)
