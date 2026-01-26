# reads file contents in a docker container

from pathlib import Path

# Get the current working directory
current_dir = Path.cwd()

# Identify the name of this specific script so we can skip it
current_file = Path(__file__).name

print(f"Files in {current_dir}:")

# Loop through everything in the current folder
for filepath in current_dir.iterdir():
    # If the file is this script itself, skip to the next item
    if filepath.name == current_file:
        continue

    # Print the name of the file or folder found
    print(f" - {filepath.name}")

    # If it's a file (not a folder), read and print its text content
    if filepath.is_file():
        try:
            content = filepath.read_text(encoding='utf-8')
            print(f"    Content: {content}")
        except Exception as e:
            print(f"    Could not read file: {e}")