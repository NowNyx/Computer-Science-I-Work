import os
import random
directory_path = "C:/Users/nowny/Downloads/test"
all_entries = os.listdir(directory_path)
files = [entry for entry in all_entries if os.path.isfile(os.path.join(directory_path, entry))]

if files:
    random_filename = random.choice(files)
    filepath = os.path.join(directory_path, random_filename)
    print(f"Deleting: {filepath} ")
    os.remove(filepath)
else:
    print("No files found.")