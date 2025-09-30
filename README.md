# Calculator TDD Kata

A Test-Driven Development (TDD) project for building a calculator application using Python.

## Prerequisites

- Python 3.10 or higher
- [UV](https://docs.astral.sh/uv/) package manager

### Installing UV

If you don't have UV installed, you can install it using:

```bash
# On macOS and Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Or using pip
pip install uv
```

## Setup Instructions

Follow these steps to set up the project on your local machine:

### 1. Clone the Repository

```bash
git clone <repository-url>
cd calculator-tdd
```

### 2. Create Virtual Environment

```bash
uv venv .venv
```

### 3. Activate Virtual Environment

**On Linux/macOS:**

```bash
source ./.venv/bin/activate
```

**On Windows:**

```cmd
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
uv pip install -r pyproject.toml --group dev
```

This will install:

- **Main dependencies:** pytest, pytest-cov
- **Development dependencies:** black, flake8, isort, mypy

## Development Commands

### Running the Application

```bash
python main.py
```

### Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=string_calculator

# Run tests with verbose output
pytest -v
```

## Troubleshooting

### Virtual Environment Issues

If you encounter issues with the virtual environment:

```bash
# Remove existing virtual environment
rm -rf .venv

# Create a new one
uv venv .venv

# Reactivate and reinstall dependencies
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
uv pip install -r pyproject.toml --group dev
```

### Dependency Issues

If you have dependency conflicts:

```bash
# Update UV
uv self update

# Clear UV cache
uv cache clean

# Reinstall dependencies
uv pip install -r pyproject.toml --group dev
```

---

## Tasks

For tasks refer to `Task.md`
