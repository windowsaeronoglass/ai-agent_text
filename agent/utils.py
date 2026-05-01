import os

def read_code_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def get_python_files(directory):
    py_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".py"):
                py_files.append(os.path.join(root, file))
    return py_files
