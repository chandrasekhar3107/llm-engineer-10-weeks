# Python Environment Setup (Windows / PowerShell)

Reusable reference for starting any Python project in this repo. Each week (or project) gets its own virtual environment.

## One-time setup per project

```powershell
cd week-01-python-async
python --version
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install pydantic httpx pytest pytest-asyncio respx tenacity pydantic-settings
pip freeze > requirements.txt
```

## What each command does and why

| Command | What it does | Why |
|---------|--------------|-----|
| `cd week-01-python-async` | Moves the terminal into the project folder | The `.venv`, code and `requirements.txt` should live inside this week's folder |
| `python --version` | Prints the installed Python version | Confirms Python is installed and is 3.10 or newer |
| `python -m venv .venv` | Creates a virtual environment (isolated copy of Python) in a `.venv` folder | Each project gets its own packages, so versions never clash between projects |
| `.venv\Scripts\Activate.ps1` | Activates the environment in this terminal | Makes `python` and `pip` use the ones inside `.venv`; the prompt shows `(.venv)` |
| `pip install ...` | Downloads packages from PyPI into the active environment | Installs the tools the project needs (dependencies come along automatically) |
| `pip freeze > requirements.txt` | Saves exact installed package versions to a file | Lets anyone recreate the same environment with `pip install -r requirements.txt` |

## Packages used in Week 1

| Package | Purpose | .NET analogy |
|---------|---------|--------------|
| `pydantic` | Data models with validation (`LLMRequest`, `LLMResponse`) | DTOs + DataAnnotations / FluentValidation |
| `httpx` | HTTP client with async support | `HttpClient` |
| `pytest` | Test framework | xUnit / NUnit |
| `pytest-asyncio` | Lets pytest run `async` tests | async tests in xUnit |
| `respx` | Mocks HTTPX requests in tests | Moq / WireMock for `HttpClient` |
| `tenacity` | Retries with exponential backoff | Polly |
| `pydantic-settings` | Reads config from environment variables / `.env` | `IConfiguration` / appsettings |

## Every new working session

```powershell
cd week-01-python-async
.venv\Scripts\Activate.ps1
```

Activation only lasts for that terminal window. Close the window and you need to activate again. The `(.venv)` prefix in the prompt confirms it's active.

## Recreate the environment on another machine

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Useful checks

```powershell
pip list          # show installed packages
deactivate        # leave the virtual environment
```

## Common problems

- **Activate script blocked:** run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then activate again.
- **`pip install` went to the wrong place:** you forgot to activate; the prompt had no `(.venv)`.
- **`.venv` showing up in Git:** it should be ignored by `.gitignore`; never commit it.
- **Secrets:** keep API keys in a `.env` file (ignored by Git), never in code.
