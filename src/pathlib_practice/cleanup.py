from pathlib import Path
import shutil


def main():
    print("--- 1. Deleting Files (unlink) ---")
    temp_file = Path("data") / "to_be_deleted.txt"
    temp_file.write_text("Goodbye, world.")

    if temp_file.exists():
        print(f"File {temp_file} created.")
        temp_file.unlink()  # missing_ok=True is available in Python 3.8+
        print(f"File {temp_file} deleted.")

    print("\n--- 2. Deleting Directories (rmdir vs shutil.rmtree) ---")
    temp_dir = Path("data") / "temp_folder"
    temp_dir.mkdir(exist_ok=True)

    # rmdir only works on empty directories
    print(f"Deleting empty dir: {temp_dir}")
    temp_dir.rmdir()

    # Example of non-empty directory deletion
    busy_dir = Path("data") / "busy_folder"
    busy_dir.mkdir(exist_ok=True)
    (busy_dir / "waste.txt").touch()

    print(f"Deleting non-empty dir: {busy_dir}")
    try:
        busy_dir.rmdir()  # This will fail
    except OSError as e:
        print(f"Caught expected error: {e}")
        # Safe way to delete non-empty tree using shutil
        shutil.rmtree(busy_dir)
        print("Successfully deleted non-empty dir using shutil.rmtree()")


if __name__ == "__main__":
    main()
