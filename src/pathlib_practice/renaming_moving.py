from pathlib import Path

def main():
    print("--- 1. Changing Name and Suffix (Virtual Manipulation) ---")
    original_path = Path("data/example.txt")
    
    # with_name returns a new path with the name changed
    new_name = original_path.with_name("renamed_example.txt")
    print(f"Original: {original_path}")
    print(f"With new name: {new_name}")
    
    # with_suffix returns a new path with the suffix changed
    backup_path = original_path.with_suffix(".bak")
    print(f"With new suffix: {backup_path}")

    print("\n--- 2. Renaming and Moving Files (Action) ---")
    data_dir = Path("data")
    temp_file = data_dir / "temp_to_rename.txt"
    temp_file.write_text("This file will be renamed.")

    # Simple rename in the same directory
    renamed_file = data_dir / "renamed_temp.txt"
    temp_file.rename(renamed_file)
    print(f"Renamed {temp_file} to {renamed_file}")

    # Moving to a different directory
    backups_dir = data_dir / "backups"
    backups_dir.mkdir(exist_ok=True)
    moved_file = backups_dir / renamed_file.name
    
    # rename() can also move files
    renamed_file.rename(moved_file)
    print(f"Moved {renamed_file} to {moved_file}")

    # Cleanup (for demonstration purposes, though we'll have a cleanup script)
    # moved_file.unlink()

if __name__ == "__main__":
    main()
