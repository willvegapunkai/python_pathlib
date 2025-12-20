# Pathlib Tutorial Guide

This guide covers the basic and practical usage of Python's `pathlib`. It is generally preferred over the older `os.path` module because it treats paths as **objects** rather than strings, making your code more readable and reliable.

## 1. Basic Usage
File: `src/pathlib_practice/basic_usage.py`

Here are the fundamental operations: defining paths, checking if they exist, and inspecting their parts.

```python
from pathlib import Path

# 1. Create a Path object (does not need to exist yet)
# Use .cwd() for current working directory
current_dir = Path.cwd()
file_path = current_dir / "data" / "example.txt"  # Note the use of '/' operator

print(f"Full path: {file_path}")

# 2. Check existence and type
# Note: Since the file doesn't actually exist in this demo, these might return False
if file_path.exists():
    print("It exists!")
    print(f"Is file? {file_path.is_file()}")
    print(f"Is dir?  {file_path.is_dir()}")
else:
    print("File does not exist yet.")

# 3. Access path components
print(f"Name:   {file_path.name}")    # example.txt
print(f"Stem:   {file_path.stem}")    # example
print(f"Suffix: {file_path.suffix}")  # .txt
print(f"Parent: {file_path.parent}")  # .../data
```

## 2. Practical Usage (Searching & Manipulation)
This is where `pathlib` shines. You can perform complex file system operations with very little code.

### A. Searching with Wildcards (`glob`)
File: `src/pathlib_practice/searching_files.py`

You can easily find files matching a pattern.

```python
from pathlib import Path

p = Path('.') # Start in current directory

print("--- txt files in current dir ---")
# Find all .txt files in the current folder only
txt_files = list(p.glob('*.txt'))
for f in txt_files:
    print(f)

print("\n--- py files recursively ---")
# Find all .py files recursively (in current folder AND subfolders)
# 'rglob' stands for recursive glob, equivalent to glob('**/*.py')
all_py_files = list(p.rglob('*.py'))

print(f"Found {len(all_py_files)} Python files.")
for f in all_py_files:
    print(f)

print("\n--- Large JSON files ---")
# Iterate and filter
for file in p.glob('*.json'):
    if file.stat().st_size > 1024: # File size > 1KB
        print(f"Large JSON file: {file.name}")
```

### B. Reading and Writing Files
File: `src/pathlib_practice/read_write_files.py`

`pathlib` provides simple methods to read/write text or bytes without needing the `with open(...)` context manager for simple use cases.

```python
from pathlib import Path

config_file = Path('settings.conf')

# Write text
print(f"Writing to {config_file}...")
config_file.write_text("mode=production\nverbose=true")

# Read text
print(f"Reading from {config_file}...")
content = config_file.read_text()
print("--- Content Start ---")
print(content)
print("--- Content End ---")
```

### C. Path Manipulation & Directory Creation
File: `src/pathlib_practice/path_manipulation.py`

Handling directories safely is much easier.

```python
from pathlib import Path

# Create a complex path
archive_dir = Path('backups') / '2023' / 'october'

print(f"Creating directory: {archive_dir}")
# Create all directories in the path at once.
# exist_ok=True prevents errors if the folder already exists.
# parents=True creates missing parent folders ('backups' and '2023').
archive_dir.mkdir(parents=True, exist_ok=True)

if archive_dir.exists():
    print("Directory created successfully.")

# Relative paths
full_path = Path('/usr/local/bin/python')
base = Path('/usr/local')

# Get path relative to another
print(f"\nPath: {full_path}")
print(f"Base: {base}")
print(f"Relative: {full_path.relative_to(base)}") # Output: bin/python
```

## Summary Comparison
| Old Way (`os.path`) | Modern Way (`pathlib`) |
| :--- | :--- |
| `os.path.join(a, b)` | `a / b` |
| `os.makedirs(path, exist_ok=True)` | `path.mkdir(parents=True, exist_ok=True)` |
| `glob.glob('**/*.py')` | `path.rglob('*.py')` |
| `os.path.basename(path)` | `path.name` |
