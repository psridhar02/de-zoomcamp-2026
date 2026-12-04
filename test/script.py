from pathlib import Path

current_dir = Path.cwd() # cwd = current working directory/folder
current_file = Path(__file__).name # script.py is the current file

print(f"Files in {current_dir}:") # prints the path of where the current dir sits in 

# looping through each item in the directory (file1.txt, file2.txt, file3.txt, script.py)
for filepath in current_dir.iterdir():
    if filepath.name == current_file: # if the file name is our current file we continue we dont print it out
        continue

    print(f"  - {filepath.name}") # makes a bullet point list of the file name

    if filepath.is_file():
        content = filepath.read_text(encoding='utf-8')
        print(f"    Content: {content}") # prints the content for each file (what read_text does)