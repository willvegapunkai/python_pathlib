from pathlib import Path
import datetime


def main():
    print("--- 1. File Metadata (stat) ---")
    current_file = Path(__file__)
    stats = current_file.stat()

    print(f"File: {current_file.name}")
    print(f"Size: {stats.st_size} bytes")

    # Format timestamps
    modified_time = datetime.datetime.fromtimestamp(stats.st_mtime)
    print(f"Modified: {modified_time}")

    print("\n--- 2. Resolving Paths ---")
    relative_path = Path("src/pathlib_practice/metadata.py")
    # resolve() makes a path absolute and resolves symlinks
    absolute_path = relative_path.resolve()
    print(f"Relative: {relative_path}")
    print(f"Absolute: {absolute_path}")

    print("\n--- 3. Creating Files (touch) ---")
    new_file = Path("data") / "touched_file.empty"
    # touch() creates an empty file or updates the timestamp
    # exist_ok=True means it won't raise an error if the file already exists
    new_file.touch(exist_ok=True)
    print(f"Created/Updated: {new_file}")
    if new_file.exists():
        print("Verification: File exists.")


if __name__ == "__main__":
    main()
