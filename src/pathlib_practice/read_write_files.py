from pathlib import Path

config_file = Path("data/settings.conf")

# Write text
print(f"Writing to {config_file}...")
config_file.write_text("mode=production\nverbose=true")

# Read text
print(f"Reading from {config_file}...")
content = config_file.read_text()
print("--- Content Start ---")
print(content)
print("--- Content End ---")
