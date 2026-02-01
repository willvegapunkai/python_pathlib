from pathlib import Path


def organize_files(target_dir):
    """
    Organizes files in the target directory into subdirectories based on their extension.
    """
    path = Path(target_dir)

    if not path.is_dir():
        print(f"Error: {target_dir} is not a directory.")
        return

    print(f"Organizing files in: {path.resolve()}")

    # Iterate through files in the directory
    for item in path.iterdir():
        # Only process files, skip directories
        if item.is_file():
            # Get the extension (without the dot)
            ext = item.suffix[1:].lower()

            # If the file has no extension, put it in 'misc'
            if not ext:
                ext = "misc"

            # Create a subdirectory for this extension
            dest_dir = path / ext
            dest_dir.mkdir(exist_ok=True)

            # Define the destination path
            dest_path = dest_dir / item.name

            # Move the file
            print(f"Moving {item.name} -> {dest_dir.name}/")
            item.rename(dest_path)


def main():
    # Use the 'data' directory for this exercise
    target = "data"
    organize_files(target)
    print("\nOrganization complete!")


if __name__ == "__main__":
    main()
