"""Reporting API: coordinates the four calculation services over HTTP."""

import os
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Reporting API", version="1.0.0")

SERVICE_URLS = {
    "addition": os.getenv("ADDITION_URL", "http://127.0.0.1:8001"),
    "subtraction": os.getenv("SUBTRACTION_URL", "http://127.0.0.1:8002"),
    "multiplication": os.getenv("MULTIPLICATION_URL", "http://127.0.0.1:8003"),
    "division": os.getenv("DIVISION_URL", "http://127.0.0.1:8004"),
}


class ReportRequest(BaseModel):
    a: float = Field(..., allow_inf_nan=False)
    b: float = Field(..., allow_inf_nan=False)


def call_service(name: str, base_url: str, a: float, b: float):
    """Call one service with a finite timeout; return a normalized result."""
    try:
        response = requests.post(
            f"{base_url}/calculate",
            json={"a": a, "b": b},
            timeout=(2, 5),
        )
        response.raise_for_status()
        body = response.json()
        return name, {"status": "ok", "result": body["result"], "summary": body["summary"]}
    except requests.Timeout:
        return name, {"status": "error", "message": "Service timed out"}
    except requests.ConnectionError:
        return name, {"status": "error", "message": "Service is unavailable"}
    except requests.HTTPError as exc:
        status = exc.response.status_code if exc.response is not None else "unknown"
        return name, {"status": "error", "message": f"Service returned HTTP {status}"}
    except (ValueError, KeyError):
        return name, {"status": "error", "message": "Service returned an invalid response"}


@app.get("/health")
def health():
    return {"status": "ok", "service": "Reporting API"}


@app.post("/report")
def create_report(payload: ReportRequest):
    results = {}
    # Parallel calls reduce total waiting time when services are independent.
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [
            pool.submit(call_service, name, url, payload.a, payload.b)
            for name, url in SERVICE_URLS.items()
        ]
        for future in as_completed(futures):
            name, result = future.result()
            results[name] = result

    successful = sum(item["status"] == "ok" for item in results.values())
    return {
        "input": {"a": payload.a, "b": payload.b},
        "successful_services": successful,
        "total_services": len(SERVICE_URLS),
        "overall_status": "complete" if successful == 4 else "partial",
        "results": results,
    }
