"""A standalone client that calls all five APIs using requests."""

import argparse
import json
import requests

SERVICES = {
    "addition": "http://127.0.0.1:8001",
    "subtraction": "http://127.0.0.1:8002",
    "multiplication": "http://127.0.0.1:8003",
    "division": "http://127.0.0.1:8004",
}


def call_api(name, base_url, a, b):
    response = requests.post(
        f"{base_url}/calculate",
        json={"a": a, "b": b},
        timeout=(2, 5),
    )
    response.raise_for_status()
    return name, response.json()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type=float, default=10)
    parser.add_argument("--b", type=float, default=20)
    args = parser.parse_args()

    print("Calling four calculation APIs...")
    for name, url in SERVICES.items():
        try:
            service_name, result = call_api(name, url, args.a, args.b)
            print(f"{service_name}: {result['summary']} [result={result['result']}]")
        except requests.RequestException as exc:
            print(f"{name}: request failed: {exc}")

    print("\nCalling Reporting API...")
    try:
        response = requests.post(
            "http://127.0.0.1:8005/report",
            json={"a": args.a, "b": args.b},
            timeout=(2, 10),
        )
        response.raise_for_status()
        print(json.dumps(response.json(), indent=2))
    except requests.RequestException as exc:
        print(f"reporting: request failed: {exc}")


if __name__ == "__main__":
    main()
