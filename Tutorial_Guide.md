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

print("\n" + "=" * 30)
print("1. Create a Path object (does not need to exist yet)")
print("=" * 30)
print(f"Full path: {file_path}")

# 2. Check existence and type
# Note: Since the file doesn't actually exist in this demo, these might return False
print("\n" + "=" * 30)
print("2. Check existence and type")
print("=" * 30)
if file_path.exists():
    print("It exists!")
    print(f"Is file? {file_path.is_file()}")
    print(f"Is dir?  {file_path.is_dir()}")
else:
    print("File does not exist yet (expected for this demo).")

# 3. Access path components
print("\n" + "=" * 30)
print("3. Access path (object of Path) components even if the file does not exist")
print("=" * 30)
print(f"Name:   {file_path.name}")  # example.txt
print(f"Stem:   {file_path.stem}")  # example
print(f"Suffix: {file_path.suffix}")  # .txt
print(f"Parent: {file_path.parent}")  # .../data

# 4. Success Accessing the file
print("\n" + "=" * 30)
print("4. Success Accessing the file")
print("=" * 30)

file_path = current_dir / "data" / "txt/example.txt"

if file_path.exists():
    print(f"{file_path} exists!")
    print(f"Is file? {file_path.is_file()}")
    print(f"Is dir?  {file_path.is_dir()}")
else:
    print("File does not exist yet (expected for this demo).")
```

## 2. Practical Usage (Searching & Manipulation)
This is where `pathlib` shines. You can perform complex file system operations with very little code.

### A. Searching with Wildcards (`glob`)
File: `src/pathlib_practice/searching_files.py`

You can easily find files matching a pattern.

```python
from pathlib import Path

p = Path("data")  # Start in data directory

print("--- txt files in current dir ---")
# Find all .txt files in the current folder only
txt_files = list(p.glob("*.txt"))
for f in txt_files:
    print(f)

print("\n--- py files recursively ---")
# Find all .py files recursively (in current folder AND subfolders)
# 'rglob' stands for recursive glob, equivalent to glob('**/*.py')
# Note: Searching from 'data' will only find .py files if they are in 'data'
all_py_files = list(p.rglob("*.py"))

print(f"Found {len(all_py_files)} Python files in {p}.")
for f in all_py_files:
    print(f)

# 3. Find files based on size
print("\n--- Large JSON files ---")
# Iterate and filter
for file in p.rglob("*.json"):
    if file.stat().st_size > 1024:  # File size > 1KB
        print(f"Large JSON file: {file.name}")
```

### B. Reading and Writing Files
File: `src/pathlib_practice/read_write_files.py`

`pathlib` provides simple methods to read/write text or bytes without needing the `with open(...)` context manager for simple use cases.

```python
from pathlib import Path

config_file = Path("data/settings.conf")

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

# Create a complex path inside the data directory
archive_dir = Path("data") / "backups" / "2023" / "october"

print(f"Creating directory: {archive_dir}")
# Create all directories in the path at once.
# exist_ok=True prevents errors if the folder already exists.
# parents=True creates missing parent folders.
archive_dir.mkdir(parents=True, exist_ok=True)

if archive_dir.exists():
    print("Directory created successfully.")

# Relative paths
full_path = Path("/usr/local/bin/python")
base = Path("/usr/local")

# Get path relative to another
print(f"\nPath: {full_path}")
print(f"Base: {base}")
try:
    print(f"Relative: {full_path.relative_to(base)}")  # Output: bin/python
except ValueError as e:
    print(f"Error calculating relative path: {e}")
```

### D. Advanced: Renaming & Moving
File: `src/pathlib_practice/renaming_moving.py`

You can manipulate paths before performing actions, or rename/move files directly.

```python
from pathlib import Path

# 1. Virtual Manipulation (Returns new Path objects)
original_path = Path("data/example.txt")

# with_name returns a new path with the name changed
new_name = original_path.with_name("renamed_example.txt")
print(f"With new name: {new_name}")

# with_suffix returns a new path with the suffix changed
backup_path = original_path.with_suffix(".bak")
print(f"With new suffix: {backup_path}")

# 2. Actual Renaming/Moving
data_dir = Path("data")
temp_file = data_dir / "temp_to_rename.txt"
temp_file.write_text("This file will be renamed.")

# Simple rename/move
renamed_file = data_dir / "renamed_temp.txt"
temp_file.rename(renamed_file)
```

### E. Metadata & Resolution
File: `src/pathlib_practice/metadata.py`

Get information about files and find their absolute locations.

```python
from pathlib import Path
import datetime

# 1. File Metadata (stat)
current_file = Path("src/pathlib_practice/metadata.py")
stats = current_file.stat()
print(f"Size: {stats.st_size} bytes")

# 2. Resolving Paths
relative_path = Path("src/pathlib_practice/metadata.py")
# resolve() makes a path absolute and resolves symlinks
absolute_path = relative_path.resolve()
print(f"Absolute: {absolute_path}")

# 3. Creating Files (touch)
new_file = Path("data") / "touched_file.empty"
# touch() creates an empty file or updates the timestamp
# exist_ok=True means it won't raise an error if the file already exists
new_file.touch(exist_ok=True)
```

### F. Safe Deletion
File: `src/pathlib_practice/cleanup.py`

How to remove files and directories.

```python
from pathlib import Path
import shutil

# Delete file
temp_file = Path("data") / "to_be_deleted.txt"
if temp_file.exists():
    temp_file.unlink() # missing_ok=True is available in Python 3.8+

# Delete empty directory
temp_dir = Path("data") / "temp_folder"
if temp_dir.exists():
    temp_dir.rmdir()

# Delete non-empty directory (requires shutil)
busy_dir = Path("data") / "busy_folder"
if busy_dir.exists():
    shutil.rmtree(busy_dir)
```

### 3. Practical Exercise: File Organizer
File: `src/pathlib_practice/organizer.py`

A real-world example: sorting a messy directory into folders based on file extensions.

```python
from pathlib import Path

def organize_files(target_dir):
    path = Path(target_dir)
    for item in path.iterdir():
        if item.is_file():
            # Get extension (e.g., 'txt')
            ext = item.suffix[1:].lower() or "misc"
            dest_dir = path / ext
            dest_dir.mkdir(exist_ok=True)
            # Move the file
            item.rename(dest_dir / item.name)

organize_files("data")
```

## 4. Challenges
Test your skills! Solutions are available in the project root as `challenge_X_... .py` files.

1. **The Scout (`challenge_1_scout.py`)**: Write a script to find the largest file in your project recursively.
2. **The Backup (`challenge_2_backup.py`)**: Write a script that finds all `.py` files and creates a copy of each with a `.py.bak` extension in a `backups/` directory.
3. **The Janitor (`challenge_3_janitor.py`)**: Write a script that deletes all empty directories within a given path.


## Summary Comparison
| Old Way (`os.path`) | Modern Way (`pathlib`) |
| :--- | :--- |
| `os.path.join(a, b)` | `a / b` |
| `os.makedirs(path, exist_ok=True)` | `path.mkdir(parents=True, exist_ok=True)` |
| `glob.glob('**/*.py')` | `path.rglob('*.py')` |
| `os.path.basename(path)` | `path.name` |
