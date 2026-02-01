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
