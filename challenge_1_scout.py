# The Scout: Write a script to find the largest file in your project recursively.
from pathlib import Path


# Get the current directory
current_dir = Path.cwd()

# Find the largest file recursively
# rglob("*") return the objects of the files
# so using lambda to get the size of the file
largest_file = max(current_dir.rglob("*"), key=lambda x: x.stat().st_size)

# Print the largest file
print(f"The largest file in {current_dir} is {largest_file}")
