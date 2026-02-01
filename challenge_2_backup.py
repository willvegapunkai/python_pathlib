# The Backup: Write a script that finds all .py files and creates a copy of each with a .py.bak extension in a backups/ directory.
from pathlib import Path

# Get the current directory
current_dir = Path.cwd()

# Create the backups directory
backups_dir = current_dir / "backups"
# exist_ok=True means it won't raise an error if the directory already exists
backups_dir.mkdir(exist_ok=True)

# Find all .py files recursively
py_files = current_dir.rglob("*.py")

# Copy each .py file to the backups directory with a .py.bak extension
for py_file in py_files:
    # Create the backup file path
    backup_file = backups_dir / (py_file.name + ".bak")
    # Copy the file
    py_file.copy(backup_file)
    print(f"Backed up: {py_file} -> {backup_file}")
