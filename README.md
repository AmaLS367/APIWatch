# APIWatch

A small asynchronous tool for checking HTTP API endpoints.

## Tech Stack

- Python 3.12+
- asyncio
- HTTPX
- Rich

## Installation

Requires Python 3.12+.

With `uv`:

```bash
uv tool install apiwatch-cli
```

Or with `pip`:

```bash
pip install apiwatch-cli
```

To run from source:

1. Clone the repository:

   ```bash
   git clone https://github.com/AmaLS367/APIWatch.git
   cd APIWatch
   ```

2. Install the dependencies:

   ```bash
   uv sync
   ```

## Usage

To check an endpoint, run:

```bash
uv run apiwatch check https://example.com
```

You can also check multiple endpoints at once:

```bash
uv run apiwatch check https://example.com https://github.com
```

## Screenshot

![APIWatch running in the terminal](https://raw.githubusercontent.com/AmaLS367/APIWatch/master/docs/assets/screenshot.png)

## AI Disclosure

AI was used only as a learning tutor: to explain concepts and answer questions while I was studying. It was not used to write any of the project's code or anything else in this repository.

## License

MIT
