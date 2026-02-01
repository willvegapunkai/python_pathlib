# Pathlib Practice & Tutorial

This project is a comprehensive guide and practice sandbox for Python's `pathlib` module. It explores modern file path manipulation, moving away from the older `os.path` module towards a more readable, object-oriented approach.

---

## 🚀 Quick Start

This project uses [`uv`](https://github.com/astral-sh/uv) for fast, reliable Python package management.

### Project Structure

```text
pathlib_practice/
├── pyproject.toml      # Project configuration
├── README.md           # This guide
├── Tutorial_Guide.md   # Detailed step-by-step tutorial (copy of this README)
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

### How to Run

You can run any of the scripts directly using `uv`:

```bash
# Core Examples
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

## 📖 Pathlib Tutorial Guide

This guide covers everything from fundamental operations to practical file system automation.

### 1. Basic Usage
File: `src/pathlib_practice/basic_usage.py`

Defining paths, checking existence, and inspecting components.

```python
from pathlib import Path

# 1. Create a Path object (does not need to exist yet)
current_dir = Path.cwd()
file_path = current_dir / "data" / "example.txt"  # Note the use of '/' operator

print(f"Full path: {file_path}")

# 2. Check existence and type
if file_path.exists():
    print("It exists!")
    print(f"Is file? {file_path.is_file()}")
else:
    print("File does not exist yet (expected for this demo).")

# 3. Access path components
print(f"Name:   {file_path.name}")    # example.txt
print(f"Stem:   {file_path.stem}")    # example
print(f"Suffix: {file_path.suffix}")  # .txt
print(f"Parent: {file_path.parent}")  # .../data
```

### 2. Searching with Wildcards (`glob`)
File: `src/pathlib_practice/searching_files.py`

```python
from pathlib import Path

p = Path("data")

print("--- txt files in current dir ---")
for f in p.glob("*.txt"):
    print(f)

print("\n--- py files recursively ---")
# 'rglob' stands for recursive glob, equivalent to glob('**/*.py')
all_py_files = list(p.rglob("*.py"))
print(f"Found {len(all_py_files)} Python files in {p}.")
```

### 3. Reading and Writing Files
File: `src/pathlib_practice/read_write_files.py`

```python
from pathlib import Path

config_file = Path("data/settings.conf")

# Write text
config_file.write_text("mode=production\nverbose=true")

# Read text
content = config_file.read_text()
print(content)
```

### 4. Path Manipulation & Directory Creation
File: `src/pathlib_practice/path_manipulation.py`

```python
from pathlib import Path

# Create a complex path safely
archive_dir = Path("data") / "backups" / "2023" / "october"
archive_dir.mkdir(parents=True, exist_ok=True)

# Relative paths
full_path = Path("/usr/local/bin/python")
base = Path("/usr/local")
print(f"Relative: {full_path.relative_to(base)}")  # Output: bin/python
```

### 5. Renaming & Moving
File: `src/pathlib_practice/renaming_moving.py`

```python
from pathlib import Path

# 1. Virtual Manipulation
original_path = Path("data/example.txt")
new_name = original_path.with_name("renamed_example.txt")
backup_path = original_path.with_suffix(".bak")

# 2. Actual Renaming/Moving
data_dir = Path("data")
temp_file = data_dir / "temp_to_rename.txt"
temp_file.write_text("Moving...")

renamed_file = data_dir / "renamed_temp.txt"
temp_file.rename(renamed_file)
```

### 6. Metadata & Resolution
File: `src/pathlib_practice/metadata.py`

```python
from pathlib import Path

current_file = Path("src/pathlib_practice/metadata.py")
stats = current_file.stat()
print(f"Size: {stats.st_size} bytes")

# Resolve to absolute path
print(f"Absolute: {current_file.resolve()}")

# Create empty file
Path("data/touched_file.empty").touch(exist_ok=True)
```

### 7. Safe Deletion
File: `src/pathlib_practice/cleanup.py`

```python
from pathlib import Path
import shutil

# Delete file
temp_file = Path("data") / "to_be_deleted.txt"
if temp_file.exists():
    temp_file.unlink()

# Delete directories
temp_dir = Path("data") / "temp_folder"
if temp_dir.exists():
    temp_dir.rmdir() # Only works if empty

# Delete non-empty directory
shutil.rmtree("data/busy_folder", ignore_errors=True)
```

---

## 🛠️ Practical Exercise: File Organizer
File: `src/pathlib_practice/organizer.py`

A real-world example: sorting a messy directory into folders based on file extensions.

```python
from pathlib import Path

def organize_files(target_dir):
    path = Path(target_dir)
    for item in path.iterdir():
        if item.is_file():
            ext = item.suffix[1:].lower() or "misc"
            dest_dir = path / ext
            dest_dir.mkdir(exist_ok=True)
            item.rename(dest_dir / item.name)

organize_files("data")
```

---

## 🏆 Challenges
Test your skills! Solutions are available in the project root.

1. **The Scout (`challenge_1_scout.py`)**: Find the largest file in your project recursively.
2. **The Backup (`challenge_2_backup.py`)**: Create a `.py.bak` copy of all Python files in a `backups/` directory.
3. **The Janitor (`challenge_3_janitor.py`)**: Delete all empty directories within a given path.

---

## ⚡ Summary Comparison

| Old Way (`os.path`) | Modern Way (`pathlib`) |
| :--- | :--- |
| `os.path.join(a, b)` | `a / b` |
| `os.makedirs(path, exist_ok=True)` | `path.mkdir(parents=True, exist_ok=True)` |
| `glob.glob('**/*.py')` | `path.rglob('*.py')` |
| `os.path.basename(path)` | `path.name` |
| `os.path.splitext(path)[0]` | `path.stem` |
| `os.path.abspath(path)` | `path.resolve()` |
