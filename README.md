# Pathlib Practice

This project explores Python's `pathlib` module for modern file path manipulation. It is organized as a Python project managed by [`uv`](https://github.com/astral-sh/uv).

## Project Structure

```text
pathlib_practice/
├── pyproject.toml      # Project configuration
├── README.md           # This guide
├── Tutorial_Guide.md   # Detailed step-by-step tutorial
├── challenge_1_scout.py
├── challenge_2_backup.py
├── challenge_3_janitor.py
├── data/               # Sample data directory
├── src/
│   └── pathlib_practice/
│       ├── __init__.py
│       ├── basic_usage.py
│       ├── cleanup.py
│       ├── metadata.py
│       ├── organizer.py
│       ├── path_manipulation.py
│       ├── read_write_files.py
│       ├── renaming_moving.py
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
uv run src/pathlib_practice/renaming_moving.py
uv run src/pathlib_practice/metadata.py
uv run src/pathlib_practice/cleanup.py
uv run src/pathlib_practice/organizer.py

# Challenges
uv run challenge_1_scout.py
uv run challenge_2_backup.py
uv run challenge_3_janitor.py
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
print(f"Parent: {file_path.parent}")  # .../data
```

## 2. Practical Usage (Searching & Manipulation)

### A. Searching with Wildcards (`glob`)
File: `src/pathlib_practice/searching_files.py`

```python
from pathlib import Path

p = Path("data")
# Find all .py files recursively
all_py_files = list(p.rglob("*.py"))
```

### B. Reading and Writing Files
File: `src/pathlib_practice/read_write_files.py`

```python
from pathlib import Path

config_file = Path("data/settings.conf")
config_file.write_text("mode=production\nverbose=true")
content = config_file.read_text()
```

### C. Path Manipulation & Directory Creation
File: `src/pathlib_practice/path_manipulation.py`

```python
from pathlib import Path

archive_dir = Path("data") / "backups" / "2023" / "october"
archive_dir.mkdir(parents=True, exist_ok=True)
```

## Summary Comparison
| Old Way (`os.path`) | Modern Way (`pathlib`) |
| :--- | :--- |
| `os.path.join(a, b)` | `a / b` |
| `os.makedirs(path, exist_ok=True)` | `path.mkdir(parents=True, exist_ok=True)` |
| `glob.glob('**/*.py')` | `path.rglob('*.py')` |
| `os.path.basename(path)` | `path.name` |
