# CLAUDE.md

This file provides guidance to AI assistants working with this repository.

## Project Overview

A minimal Python chatbot that demonstrates basic integration with the Anthropic Claude API via direct HTTP requests. The application provides an interactive command-line conversation loop.

## Repository Structure

```
glowing-computing-machine/
└── main.py          # Single source file: API client + interactive loop
```

## Source File: `main.py`

### Key Functions

- **`chat_with_claude(prompt)`** (`main.py:5`) — Makes a POST request to the Anthropic API and returns the text completion. Returns `None` on request failure.
- **`__main__` block** (`main.py:20`) — Interactive REPL loop: reads user input, calls `chat_with_claude`, prints the response. Exits on `"exit"`.

### Notable Issues to Be Aware Of

1. **Hardcoded API key** (`main.py:8`): The placeholder `'YOUR_API_KEY'` must be replaced with a real key before running. Consider loading it from an environment variable instead:
   ```python
   import os
   api_key = os.environ.get('ANTHROPIC_API_KEY')
   ```

2. **Outdated API endpoint** (`main.py:12`): The code targets `/v1/chat/completions` with the `claude-instant-1` model. The current Anthropic Messages API is at `/v1/messages` with models like `claude-opus-4-6`.

3. **Incorrect response key** (`main.py:14`): `response.json()['completion']` reflects the legacy API shape; the Messages API returns content under `response.json()['content'][0]['text']`.

## Dependencies

No `requirements.txt` exists. The only non-stdlib dependency is:

| Package    | Purpose                        |
|------------|--------------------------------|
| `requests` | HTTP calls to the Anthropic API |

Install with:
```bash
pip install requests
```

## Running the Application

```bash
python main.py
```

Type messages at the `You:` prompt. Enter `exit` to quit.

## Development Conventions

- **Single-file layout**: All logic lives in `main.py`. Keep additions in that file unless the scope grows substantially.
- **Error handling**: API errors are caught with `requests.exceptions.RequestException` and printed to stdout; `None` is returned so the caller can handle gracefully.
- **No build step**: Pure Python — run directly with the interpreter.

## Testing

No test suite exists. When adding tests, use `pytest` and place them in a `tests/` directory.

## Environment Variables

| Variable            | Description                          |
|---------------------|--------------------------------------|
| `ANTHROPIC_API_KEY` | API key for authenticating with Anthropic (not yet wired up in code — see issues above) |

## Git Workflow

- Main branch: `master`
- Feature/AI branches follow the pattern: `claude/<description>-<session-id>`
- Commit messages describe *what* changed and *why* in plain language.

## CI/CD

No CI/CD pipeline is configured. If adding one, GitHub Actions is recommended.
