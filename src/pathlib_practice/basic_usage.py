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
    print("File does not exist yet (expected for this demo).")

# 3. Access path components
print(f"Name:   {file_path.name}")    # example.txt
print(f"Stem:   {file_path.stem}")    # example
print(f"Suffix: {file_path.suffix}")  # .txt
print(f"Parent: {file_path.parent}")  # .../data
