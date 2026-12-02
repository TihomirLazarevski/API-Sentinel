# Test strategy

Scope: status codes, JSON contracts, reference data, missing resources, authorization, response headers and latency budgets. Local synthetic data only for automated acceptance. Entry criteria: Python 3.11+, installed dependencies, authorized target. Exit criteria: all demo checks and pytest tests pass; review reports; manually verify GUI and CI. A failing assertion is evidence to investigate, not automatically a security vulnerability. Never run against production without explicit approval. No load or destructive tests are implemented.
