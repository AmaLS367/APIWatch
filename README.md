# APIWatch

**A lightweight, asynchronous CLI tool for checking HTTP API endpoints.**

APIWatch helps developers check the availability, HTTP status codes, and response times of multiple API endpoints directly from the terminal.

Built with Python, HTTPX, and asyncio, it supports concurrent HTTP requests with configurable concurrency limits at the core level.

> **Project status:** Early development (v0.1.0)

## Features

- **Asynchronous HTTP checks** — Check multiple endpoints concurrently using `asyncio`.
- **Concurrency limiting** — Control simultaneous requests using `asyncio.Semaphore` (default: 10).
- **Connection reuse** — Share a single `httpx.AsyncClient` across multiple requests.
- **Response time measurement** — Display HTTP response times in milliseconds.
- **HTTP status reporting** — Identify successful responses and HTTP errors.
- **Network error handling** — Handle connection failures, timeouts, and other HTTPX request errors.
- **Redirect support** — Automatically follow HTTP redirects.
- **Terminal output** — Color-coded results powered by Rich.
- **Automated testing** — Unit tests covering request handling, errors, and concurrency.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended)

## Installation

Clone the repository:

```bash
git clone https://github.com/AmaLS367/APIWatch.git
cd APIWatch
```

Install the project and its dependencies:

```bash
uv sync
```

Verify the CLI:

```bash
uv run apiwatch --help
```

## Usage

### Check a single endpoint

```bash
uv run apiwatch check https://example.com
```

Example output:

```text
Checking urls...
SUCCESS;
url: https://example.com
status code: 200
response time: 125.43 ms
```

### Check multiple endpoints

Pass multiple URLs to the `check` command:

```bash
uv run apiwatch check \
  https://example.com \
  https://github.com \
  https://www.python.org
```

APIWatch checks these endpoints concurrently and reports their individual results.

### Handle HTTP errors

If a server responds with an unsuccessful HTTP status code, APIWatch reports the returned status:

```text
HTTP ERROR;
url: https://example.com/missing
status code: 404
```

### Handle network errors

Connection failures and timeouts are reported separately from HTTP errors.

```text
NETWORK ERROR;
url: https://unreachable.example
error: Connection failed
```

*The outputs above are illustrative. Actual response times and error messages vary.*

## How It Works

APIWatch uses three core components:

### `check_url()`

Checks one endpoint using a shared asynchronous HTTP client.

Responsibilities:

- Send an HTTP GET request.
- Collect the HTTP status code.
- Measure response time.
- Handle network-related exceptions.
- Return a structured `CheckResult`.

### `check_urls()`

Coordinates multiple HTTP checks.

Responsibilities:

- Create a shared `httpx.AsyncClient`.
- Schedule concurrent checks with `asyncio.gather()`.
- Restrict concurrent requests using `asyncio.Semaphore`.
- Return results in the original input order.
- Close the HTTP client after completion.

### `CheckResult`

A frozen, slotted Python dataclass representing an endpoint check:

| Field | Type | Description |
|---|---|---|
| `url` | `str` | Checked endpoint |
| `status_code` | `int \| None` | HTTP response status |
| `response_time_ms` | `float \| None` | Response time in milliseconds |
| `success` | `bool` | Whether the HTTP response was successful |
| `error` | `str \| None` | Network error description, when applicable |

## Project Structure

```text
APIWatch/
├── src/
│   └── apiwatch/
│       ├── cli.py
│       ├── app.py
│       ├── commands/
│       │   ├── check.py
│       │   └── parser.py
│       └── core/
│           ├── checker.py
│           └── models.py
├── tests/
│   └── test_checker.py
├── pyproject.toml
├── uv.lock
└── README.md
```

**Architecture overview:**

- `cli.py` — CLI entry point and event loop initialization.
- `app.py` — Argument parsing and command routing.
- `commands/` — CLI commands and terminal presentation.
- `core/` — HTTP checking logic and result models.
- `tests/` — Automated tests.

## Development

Install development dependencies:

```bash
uv sync --group dev
```

### Run tests

```bash
uv run pytest -v
```

The current test suite covers:

- Successful HTTP responses
- HTTP server errors
- Network failures
- Multiple URL checks
- Empty URL lists
- Invalid concurrency values
- Maximum concurrent request limits

### Linting

```bash
uv run ruff check .
```

### Formatting

```bash
uv run ruff format .
```

To check formatting without modifying files:

```bash
uv run ruff format --check .
```

### Static type checking

```bash
uv run mypy src tests
```

The project uses strict mypy configuration.

## Roadmap

APIWatch is under active development. Planned improvements include:

- [x] Basic HTTP endpoint checking
- [x] Asynchronous HTTP requests
- [x] Concurrent checks with a shared HTTP client
- [x] Concurrency limiting using semaphores
- [x] HTTP and network error handling
- [x] Rich terminal output
- [x] Automated unit tests
- [ ] Retry mechanism with exponential backoff
- [ ] Configurable timeout and concurrency through CLI options
- [ ] YAML-based endpoint configuration
- [ ] Persistent check history using SQLite
- [ ] Scheduled and periodic monitoring
- [ ] JSON output for automation and integrations
- [ ] Endpoint uptime and latency statistics

## Current Limitations

APIWatch is currently designed for on-demand HTTP GET checks.

- Authentication headers and custom HTTP methods are not yet configurable through the CLI.
- Continuous monitoring and persistent history are not yet implemented.
- Retry policies are not yet available.
- The number of concurrent checks is currently controlled internally.

These capabilities may be added in future releases.

## Contributing

Contributions, bug reports, and suggestions are welcome.

You can open an issue or submit a pull request through the [GitHub repository](https://github.com/AmaLS367/APIWatch).

Before submitting changes, run the project's tests, lint checks, and type checker.

## Author

Developed by [AmaLS367](https://github.com/AmaLS367).

## License

MIT
