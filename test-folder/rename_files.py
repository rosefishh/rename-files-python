import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

files = os.listdir('.')

jpg_files = [f for f in files if f.endswith('.jpg')]

for i, filename in enumerate(jpg_files, start=1):
    new_name = f"Vacation_{i:03d}.jpg"
    os.rename(filename, new_name)
    print(f"Renamed: {filename}→{new_name}")

print("All Files Renamed!")

