# Python Backend Engineering: Modules, Packages & 5 FastAPI Applications

A hands-on learning project demonstrating:
- Python modules and regular packages (`__init__.py`)
- A reusable custom package installed into five independent virtual environments
- Five independent FastAPI services
- Pydantic request/response models and validation
- HTTP communication with `requests`
- Timeouts, error handling, health checks and service aggregation
- Unit tests with `pytest`
- OpenAPI/Swagger documentation

## Architecture

| Service | Port | Responsibility |
|---|---:|---|
| Addition API | 8001 | Add two numbers |
| Subtraction API | 8002 | Subtract two numbers |
| Multiplication API | 8003 | Multiply two numbers |
| Division API | 8004 | Divide two numbers |
| Reporting API | 8005 | Call the other four APIs and aggregate results |

All five services use the shared `company_utils` package. Each service has its own virtual environment and dependency installation.

## Requirements

- Python 3.11–3.13 recommended
- Internet access for installing dependencies
- Windows PowerShell, macOS Terminal, or Linux shell

Python 3.14 may work with current dependency releases, but Python 3.12 or 3.13 is a safer learning baseline.

## 1. Extract and open the project

Extract the ZIP. Open a terminal in the extracted `python_backend_modules_packages_masterclass` folder.

## 2. Create five virtual environments and install dependencies

### Windows PowerShell

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\setup_windows.ps1
```

### macOS / Linux

```bash
chmod +x scripts/setup_unix.sh
./scripts/setup_unix.sh
```

The setup scripts:
1. Create `venv_app1` through `venv_app5`.
2. Install each service's requirements in its own environment.
3. Install the shared package into every environment in editable mode.

Editable installation (`pip install -e`) means changes to `shared/company_utils` are immediately visible to all five applications without reinstalling the package.

## 3. Start all five APIs

Open five terminal windows, each at the project root.

### Windows PowerShell

```powershell
.\scripts\run_app1.ps1
.\scripts\run_app2.ps1
.\scripts\run_app3.ps1
.\scripts\run_app4.ps1
.\scripts\run_app5.ps1
```

### macOS / Linux

```bash
./scripts/run_app1.sh
./scripts/run_app2.sh
./scripts/run_app3.sh
./scripts/run_app4.sh
./scripts/run_app5.sh
```

Keep all five terminals running. Each service prints its local URL.

## 4. Open Swagger UI

- http://127.0.0.1:8001/docs
- http://127.0.0.1:8002/docs
- http://127.0.0.1:8003/docs
- http://127.0.0.1:8004/docs
- http://127.0.0.1:8005/docs

Also visit `/health` on each service.

## 5. Call the APIs from the central client

Open a sixth terminal at the project root.

Windows:
```powershell
.\venv_app5\Scripts\Activate.ps1
python clients\central_client.py
```

macOS/Linux:
```bash
source venv_app5/bin/activate
python clients/central_client.py
```

The client uses `requests` to call all five APIs and prints the results. The Reporting API itself also calls the other four services.

Try:
```bash
python clients/central_client.py --a 24 --b 6
```

## 6. Test the shared package

Activate any one environment, then run:

```bash
python -m pytest tests -v
```

To test the shared package directly:
```bash
python examples/use_shared_package.py
```

## 7. Try the module/package examples

```bash
python examples/module_demo.py
python examples/package_demo.py
```

Inspect:
- `examples/calculator_modules/`: separate `.py` modules
- `examples/calculator_package/`: a regular package with `__init__.py`
- `shared/company_utils/`: reusable package used by all backend apps

## Important concepts

### Module
A module is a Python module object, commonly created from a `.py` file. Example: `addition.py`.

### Package
A package organizes modules under a common import namespace. This project uses regular packages containing `__init__.py`. Modern Python also supports namespace packages without `__init__.py`, but regular packages are useful and explicit for this exercise.

### `__init__.py`
It can mark a directory as a regular package and can expose a convenient public API. It does not need to contain code.

### `from package.module import function`
Example:
```python
from company_utils.calculator import add
```

### Virtual environment
A virtual environment isolates installed dependencies. Five environments mean five independent dependency installations, not five copies of the Python interpreter itself.

### Reusing a custom package
The setup script installs the same local package into each environment:
```bash
python -m pip install -e ./shared
```
This is package reuse. Do not copy the same calculation functions into five applications.

## API examples

Addition:
```bash
curl -X POST http://127.0.0.1:8001/calculate \
  -H "Content-Type: application/json" \
  -d '{"a":10,"b":20}'
```

Reporting:
```bash
curl -X POST http://127.0.0.1:8005/report \
  -H "Content-Type: application/json" \
  -d '{"a":10,"b":20}'
```

PowerShell users can use Swagger UI if `curl` quoting is inconvenient.

## Troubleshooting

**`ModuleNotFoundError: company_utils`**
Activate the relevant app environment and run:
```bash
python -m pip install -e ./shared
```

**`ModuleNotFoundError: fastapi`**
You are probably using the wrong Python environment:
```bash
python -m pip install -r apps/app1/requirements.txt
```
Run the matching requirements file for the app you are starting.

**`Connection refused` from Reporting API**
Start apps 1–4 before calling the reporting endpoint. Confirm all four ports are listening.

**Port already in use**
Stop the process using that port, or change the port in the matching run script and client configuration.

**PowerShell activation blocked**
Run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Learning path: experienced-backend perspective

1. Trace a request: HTTP request -> Pydantic validation -> route -> shared service function -> response model.
2. Inspect imports and identify which file owns each function.
3. Change a shared function and observe all five services using the updated implementation.
4. Stop App 3 and call the reporting endpoint. Observe partial failure handling.
5. Send `b=0` to division. Observe domain validation.
6. Add a new module such as `statistics.py` to the shared package and expose selected functions from `__init__.py`.
7. Add a sixth API without copying shared business logic.
8. Add structured logging, authentication, configuration management and Docker Compose as next steps.

## Production notes

This is an educational local-development project, not a production deployment template. For production, add authentication/authorization, secrets management, TLS, structured logs, metrics, retries with backoff, circuit breakers, rate limiting, deployment configuration and integration tests. Avoid automatically retrying non-idempotent operations without an idempotency strategy.
