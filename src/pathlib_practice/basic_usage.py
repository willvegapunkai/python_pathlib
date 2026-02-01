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
