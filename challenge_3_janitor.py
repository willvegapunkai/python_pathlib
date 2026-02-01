# The Janitor: Write a script that deletes all empty directories within a given path.
from pathlib import Path

# Get the current directory
current_dir = Path.cwd()

# Find all empty directories recursively
all_sub_files_and_dirs = current_dir.rglob("*")

# Filter out non-directory paths and non-empty directories
# d.iterdir() returns an iterator of the directory contents
# list(d.iterdir()) returns a list of the directory contents
# not list(d.iterdir()) returns True if the directory is empty
empty_dirs = [d for d in all_sub_files_and_dirs if d.is_dir() and not list(d.iterdir())]

# Delete each empty directory
for empty_dir in empty_dirs:
    empty_dir.rmdir()
    print(f"Deleted empty directory: {empty_dir}")
