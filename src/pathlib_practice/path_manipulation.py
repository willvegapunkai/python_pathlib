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
