
<div align="center">

# 🛡️ API Sentinel

### Professional API Quality & Security Testing Platform

**Validate. Automate. Secure.**

![Version](https://img.shields.io/badge/Version-2.0.0-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-27%20Passed-success?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-blue?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)

A professional API testing framework designed for QA engineers,
automation specialists, developers, and security professionals.

[Features](#key-features) •
[Installation](#installation) •
[Architecture](#architecture) •
[Documentation](#documentation) •
[Author](#author)

</div>

---

## Overview

**API Sentinel** is a professional API quality assurance and
controlled security validation platform designed to simplify
repeatable API testing, contract validation, authentication
verification, and automated reporting.

The platform combines a desktop graphical interface, command-line
automation, configurable test suites, and CI/CD integration
into a unified testing solution.

API Sentinel helps engineering teams identify API quality issues,
validate expected behavior, and maintain consistent testing
standards throughout the software development lifecycle.

## Key Features

| Feature | Description |
|---|---|
| Desktop Application | Graphical interface for API test execution |
| CLI Automation | Command-line execution for automated pipelines |
| REST API Testing | GET, HEAD and OPTIONS request validation |
| Contract Testing | JSON Schema and response validation |
| OpenAPI Import | Import supported OpenAPI 3 JSON/YAML operations |
| Authentication | Bearer, Basic, API Key and OAuth access tokens |
| Security Validation | Required, forbidden and exact header checks |
| Negative Testing | Validate unexpected and invalid API behavior |
| Response Time | Configurable latency assertions |
| Execution History | Timestamped JSON execution records |
| Reporting | HTML, PDF, JSON, CSV and JUnit |
| Allure Integration | Allure-compatible result files |
| Docker | Containerized CLI execution configuration |
| CI/CD | GitHub Actions workflow configuration |
| Windows Distribution | Standalone executable build configuration |
| Local Demo API | Controlled environment for repeatable testing |

## Why API Sentinel?

Modern applications depend heavily on reliable and secure APIs.

API Sentinel provides a structured approach to validating API
behavior without requiring teams to manually repeat the same
verification steps.

### Business Benefits

- Reduce repetitive manual API testing.
- Improve regression testing consistency.
- Identify contract violations earlier.
- Standardize API quality validation.
- Generate reusable testing evidence.
- Support automated release quality gates.
- Improve collaboration between QA and development teams.
- Validate APIs in controlled and authorized environments.

## Architecture

```mermaid
flowchart TD
    A[Desktop GUI] --> C[API Sentinel Engine]
    B[Command Line Interface] --> C
    D[JSON Test Suites] --> C
    E[OpenAPI Import] --> D
    C --> F[Authentication Layer]
    F --> G[HTTP Request Execution]
    G --> H[Target API]
    H --> I[Response Validation]
    I --> J[Status Assertions]
    I --> K[Schema Validation]
    I --> L[Security Headers]
    I --> M[Latency Assertions]
    J --> N[Results Engine]
    K --> N
    L --> N
    M --> N
    N --> O[Reports]
    N --> P[Execution History]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Tkinter | Desktop graphical interface |
| Pytest | Automated framework validation |
| JSON Schema | API response contract validation |
| OpenAPI | API specification import |
| ReportLab | PDF report generation |
| Allure | Test result integration |
| Docker | Containerized execution |
| GitHub Actions | Continuous integration |
| PowerShell | Windows build automation |
| PyInstaller | Standalone executable packaging |

## Project Structure

```text
API-Sentinel/
│
├── .github/
│   └── workflows/
│
├── docs/
│   ├── TEST-STRATEGY.md
│   └── CLIENT-ACCEPTANCE.md
│
├── examples/
│   ├── demo.json
│   └── openapi.yaml
│
├── sentinel/
│   └── Application source code
│
├── tests/
│   ├── test_core.py
│   └── test_advanced.py
│
├── .gitignore
├── Dockerfile
├── build-windows.ps1
├── launcher.py
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Installation

### Prerequisites

- Python 3.11–3.13
- Git
- Windows or a compatible Linux environment
- Permission to access the target API

### Clone the Repository

```bash
git clone https://github.com/TihomirLazarevski/API-Sentinel.git
cd API-Sentinel
```

### Create a Virtual Environment

```powershell
py -m venv .venv
```

### Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

### Run Automated Tests

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## Quick Start

API Sentinel includes a local demonstration API that allows
users to explore the platform without accessing external
production systems.

### Step 1 — Start the Demo API

```powershell
.\.venv\Scripts\python.exe -m sentinel.demo
```

### Step 2 — Configure Demo Authentication

Open a second terminal in the project directory.

```powershell
$env:SENTINEL_TOKEN = 'demo-token'
```

### Step 3 — Launch the Desktop Application

```powershell
.\.venv\Scripts\python.exe -m sentinel.gui
```

### Step 4 — Execute the Test Suite

1. Select `examples/demo.json`.
2. Configure the local API endpoint.
3. Confirm testing authorization.
4. Execute the test suite.
5. Review the results.
6. Export the required reports.

## Command Line Interface

API Sentinel supports command-line execution for automated
testing workflows and CI/CD environments.

```powershell
.\.venv\Scripts\python.exe -m sentinel --suite examples/demo.json --base http://127.0.0.1:8765 --authorized
```

The CLI enables repeatable execution without requiring
interaction with the graphical interface.

## OpenAPI Contract Import

Import supported read-only API operations from an OpenAPI
JSON or YAML specification.

```powershell
.\.venv\Scripts\python.exe -m sentinel --import-openapi examples/openapi.yaml --save-suite imported.json
```

Imported test cases should be reviewed and configured
before execution.

The importer currently supports parameter-free read-only
operations with explicit success response codes.

## Authentication

API Sentinel supports multiple authentication configurations.

| Authentication | Environment Variable |
|---|---|
| Bearer Token | `SENTINEL_TOKEN` |
| OAuth Access Token | `SENTINEL_TOKEN` |
| API Key | `SENTINEL_API_KEY` |
| Basic Username | `SENTINEL_USER` |
| Basic Password | `SENTINEL_PASSWORD` |
| Anonymous | Not required |

Credentials are supplied through environment variables
rather than committed test suites.

Always use HTTPS when working with real credentials.

## Testing Capabilities

### Functional API Testing

- HTTP status code verification
- JSON response assertions
- Response content validation
- Required field validation
- Expected response behavior

### Contract Testing

- JSON Schema validation
- Response structure verification
- OpenAPI test suite import
- Expected data type validation

### Authentication Testing

- Authorized request validation
- Unauthorized request validation
- Bearer token handling
- API key configuration
- Basic authentication

### Controlled Security Validation

- Security response header verification
- Forbidden header detection
- Unsafe request method protection
- Invalid endpoint handling
- Authentication response validation

### Response Time Validation

- Configurable response time thresholds
- Request latency measurement
- Slow response detection

Response time assertions are intended for functional quality
checks, not full-scale performance or load testing.

## Reporting

API Sentinel provides multiple reporting formats for
engineering teams and automated testing workflows.

| Format | Use Case |
|---|---|
| HTML | Human-readable execution reports |
| PDF | Shareable testing evidence |
| JSON | Programmatic result processing |
| CSV | Spreadsheet analysis |
| JUnit XML | CI/CD test result integration |
| Allure Results | Advanced external reporting |

Allure reports can be generated using the external Allure CLI:

```bash
allure generate reports/allure-results --clean
```

Use separate result directories or clear previous results
between independent executions.

## Quality Assurance & Validation

The framework has been validated using automated tests
covering core and advanced functionality.

| Metric | Result |
|---|---|
| Automated Tests | 27 |
| Passed | 27 |
| Failed | 0 |
| Pass Rate | 100% |
| Execution Time | 2.48 seconds |
| Operating System | Windows 11 |
| Python Version | 3.13.14 |
| Test Framework | Pytest 9.2.0 |
| Demo API Scenarios | 11 |

### Automated Coverage Areas

- OpenAPI import
- Authentication handling
- API contract validation
- Negative API scenarios
- Security header assertions
- Invalid endpoint protection
- Unsafe HTTP method protection
- Report generation
- JSON Schema validation

The results represent the recorded local validation run
and are not a guarantee of compatibility with every API.

## CI/CD Integration

GitHub Actions workflow configurations are included to
support automated validation and Windows packaging.

```mermaid
flowchart LR
    A[Source Code] --> B[GitHub Actions]
    B --> C[Install Dependencies]
    C --> D[Automated Tests]
    D --> E{Quality Gate}
    E -->|Passed| F[Build Artifact]
    E -->|Failed| G[Investigate Failure]
    F --> H[Release Validation]
```

The hosted workflows and generated artifacts should be
validated before distribution.

## Docker

Build the CLI container image:

```bash
docker build -t api-sentinel .
```

Configure authorized target endpoints, credentials,
and writable report directories when running the container.

Container networking must be configured appropriately
when accessing APIs hosted on the local machine.

## Windows Application

The repository includes a Windows executable build script.

```powershell
.\build-windows.ps1
```

The build should be performed in an approved environment.

Generated executables are unsigned and require validation
before distribution.

For published versions and available assets, visit:

[GitHub Releases](https://github.com/TihomirLazarevski/API-Sentinel/releases)

## Enterprise Use Cases

API Sentinel can support:

- Software development teams
- Quality assurance departments
- API regression testing projects
- Software testing consultancies
- Integration testing workflows
- Release validation processes
- Controlled API security assessments
- API contract verification

## Security & Responsible Usage

API Sentinel is designed exclusively for legitimate,
authorized API testing.

The platform includes the following safety-oriented controls:

- Read-only HTTP request methods.
- Explicit testing authorization.
- Environment-based credential configuration.
- Disabled automatic redirects.
- Response body size limits.
- Restricted external JSON Schema retrieval.
- Unsafe endpoint path validation.

Never execute tests against systems without permission.

Do not commit API credentials, access tokens, confidential
reports, or customer information to public repositories.

## Scope & Limitations

API Sentinel is an API assertion and controlled security
validation framework, not a comprehensive penetration
testing platform.

The current release does not provide:

- Full automated OWASP API Security Top 10 scanning.
- Automated OAuth token acquisition.
- POST, PUT, PATCH or DELETE execution.
- Complete OpenAPI schema and reference resolution.
- Distributed load or performance testing.
- Digitally signed Windows executables.

Docker, hosted CI/CD, and executable distribution require
environment-specific validation before client deployment.

## Documentation

| Document | Description |
|---|---|
| [Test Strategy](docs/TEST-STRATEGY.md) | Testing approach and validation strategy |
| [Client Acceptance](docs/CLIENT-ACCEPTANCE.md) | Client acceptance and release checklist |
| [Demo Suite](examples/demo.json) | Local demonstration test scenarios |
| [OpenAPI Example](examples/openapi.yaml) | Example API specification |

## Contributing

Contributions, improvements, and constructive feedback
are welcome.

Please ensure that proposed changes:

- Include relevant automated tests.
- Maintain backward compatibility where possible.
- Follow secure coding practices.
- Do not expose credentials or sensitive information.
- Include documentation for new functionality.

## Issue Reporting

When reporting an issue, please include:

- Application version
- Operating system
- Python version
- Steps to reproduce
- Expected behavior
- Actual behavior
- Sanitized logs or screenshots

[Report an Issue](https://github.com/TihomirLazarevski/API-Sentinel/issues)

## Author

### Tihomir Lazarevski

**QA Engineer | QA Automation Engineer | API Security University Ambassador**

Focused on software quality engineering, test automation,
API security, database validation, and AI-powered
testing solutions.

[![GitHub](https://img.shields.io/badge/GitHub-TihomirLazarevski-181717?style=for-the-badge&logo=github)](https://github.com/TihomirLazarevski)

[![Email](https://img.shields.io/badge/Email-Contact-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:tihecot@gmail.com)

---

<div align="center">

### API Sentinel

**Engineering Quality. Validating Reliability. Supporting Security.**

Developed and maintained by **Tihomir Lazarevski**

Copyright © 2026 Tihomir Lazarevski

⭐ If you find this project useful, consider starring the repository.

</div>
