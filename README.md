# API Sentinel — Professional Edition 2.0.0

**Author:** Tihomir Lazarevski | API quality and controlled security validation

A desktop and CLI framework for repeatable, authorized API checks. Python 3.11–3.13 target; tested locally on the available Linux Python runtime.

## Quick start (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m sentinel.demo
```

In a second terminal from the project root:

```powershell
$env:SENTINEL_TOKEN = 'demo-token'
.\.venv\Scripts\python.exe -m sentinel.gui
```

Select `examples/demo.json`, confirm authorization and run. CLI alternative:

```powershell
.\.venv\Scripts\python.exe -m sentinel --suite examples/demo.json --base http://127.0.0.1:8765 --authorized
```

## Features

- GET, HEAD and OPTIONS checks, expected HTTP status, JSON Schema, top-level JSON equality, required/forbidden/exact headers and latency thresholds.
- Bearer tokens, externally obtained OAuth access tokens, Basic and API key authentication. Secrets supplied through environment variables, not suites.
- Offline OpenAPI 3 JSON/YAML import of parameter-free read-only operations with explicit success codes. Review imported cases before execution. No automatic schema/ref resolution or OAuth token acquisition.
- HTML, JSON, JUnit, CSV, PDF, Allure result files and timestamped JSON run history. Allure CLI is external; use `allure generate reports/allure-results --clean` after installing it. Clear or separate the results directory between independent Allure runs.
- Windows build script and GitHub Actions workflow; Docker CLI image.

## Contract import

```powershell
.\.venv\Scripts\python.exe -m sentinel --import-openapi examples/openapi.yaml --save-suite imported.json
```

## Configuration

Set `SENTINEL_TOKEN`, `SENTINEL_API_KEY`, `SENTINEL_USER`, `SENTINEL_PASSWORD` as needed. Case `auth_mode` accepts `bearer`, `api_key`, `basic`, `none`; `key_header` defaults to X-API-Key. Use HTTPS for real credentials. Use separate output folders per environment or run. Never commit credentials or confidential reports.

## Build and CI

Run `build-windows.ps1` in an approved environment, or manually trigger Windows build in GitHub Actions. The generated EXE is unsigned and requires Windows validation. Keep examples beside the executable and launch from the project root or browse to a suite. Docker: `docker build -t api-sentinel .`; mount a writable output directory and supply authorized target arguments. Container localhost is not host localhost.

## Scope and limitations

This is a read-only assertion framework, not an automated penetration scanner or comprehensive OWASP certification. No write methods, automatic OAuth flow, load testing, or full OpenAPI schema conversion. Redirects disabled; response body limited to 2 MB; external JSON Schema retrieval disabled. Only test systems with permission; use synthetic data. Windows GUI, executable, Docker and hosted CI need validation before client deployment. Reports contain case metadata; review before sharing.

## Validation

27 automated tests passed in the build environment. The local demo contains 11 scenarios. See docs/TEST-STRATEGY.md and docs/CLIENT-ACCEPTANCE.md.
