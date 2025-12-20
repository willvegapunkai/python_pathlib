# Pathlib Practice

This project explores Python's `pathlib` module for modern file path manipulation. It is organized as a Python project managed by [`uv`](https://github.com/astral-sh/uv).

## Project Structure

```text
pathlib_practice/
├── pyproject.toml      # Project configuration
├── README.md           # This guide
├── src/
│   └── pathlib_practice/
│       ├── __init__.py
│       ├── basic_usage.py
│       ├── path_manipulation.py
│       ├── read_write_files.py
│       └── searching_files.py
└── .python-version    # Managed python version
```

## How to Run

Since this project uses `uv`, you can run any of the scripts directly:

```bash
uv run src/pathlib_practice/basic_usage.py
uv run src/pathlib_practice/searching_files.py
uv run src/pathlib_practice/read_write_files.py
uv run src/pathlib_practice/path_manipulation.py
```

---

## 1. Basic Usage
File: `src/pathlib_practice/basic_usage.py`

Fundamental operations: defining paths, checking if they exist, and inspecting their parts.

```python
from pathlib import Path

# Create a Path object
current_dir = Path.cwd()
file_path = current_dir / "data" / "example.txt"

# Access path components
print(f"Name:   {file_path.name}")    # example.txt
print(f"Stem:   {file_path.stem}")    # example
print(f"Suffix: {file_path.suffix}")  # .txt
```

## 2. Practical Usage (Searching & Manipulation)

### A. Searching with Wildcards (`glob`)
File: `src/pathlib_practice/searching_files.py`

```python
from pathlib import Path

p = Path('.') # Start in current directory
all_py_files = list(p.rglob('*.py')) # Recursive search
```

### B. Reading and Writing Files
File: `src/pathlib_practice/read_write_files.py`

```python
from pathlib import Path

config_file = Path('settings.conf')
config_file.write_text("mode=production\nverbose=true")
content = config_file.read_text()
```

### C. Path Manipulation & Directory Creation
File: `src/pathlib_practice/path_manipulation.py`

```python
from pathlib import Path

archive_dir = Path('backups') / '2023' / 'october'
archive_dir.mkdir(parents=True, exist_ok=True)
```

## Summary Comparison
| Old Way (`os.path`) | Modern Way (`pathlib`) |
| :--- | :--- |
| `os.path.join(a, b)` | `a / b` |
| `os.makedirs(path, exist_ok=True)` | `path.mkdir(parents=True, exist_ok=True)` |
| `glob.glob('**/*.py')` | `path.rglob('*.py')` |
| `os.path.basename(path)` | `path.name` |
