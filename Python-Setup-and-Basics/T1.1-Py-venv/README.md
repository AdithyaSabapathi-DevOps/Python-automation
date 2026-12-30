

# Install Python 3.12+ and Create a Project with `uv` or `venv`

## Objective

Install Python 3.12 or above and create a basic Python project using either `uv` or Python's built-in `venv`.

## 1. Check Python Version

```bash
python --version
```

Make sure Python 3.12 or above is installed.

## 2. Create a Project Folder

```bash
mkdir python-project
cd python-project
```

## 3. Create a Virtual Environment

**Option 1: Using venv**

```bash
python -m venv .venv
```

Activate it:

Linux / WSL:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

**Option 2: Using uv**

```bash
uv init
uv sync
```

## 4. Verify the Setup

```bash
python --version
```

Check that the virtual environment is active before installing packages.

## Expected Project Structure

```text
python-project/
├── .venv/
├── main.py
└── pyproject.toml
```

*Note: The exact files may differ depending on whether you use `uv` or `venv`.*

## Learning Outcome

Successfully installed Python 3.12+ and created a Python project with an isolated virtual environment using `uv` or `venv`.


