import os

def scan_all(path):
    with os.scandir(path) as entries:
        for entry in entries:
            if entry.is_file(follow_symlinks=False):
                yield entry.path

            # Recurse into directories
            elif entry.is_dir(follow_symlinks=False):
                yield entry.path
                yield from scan_all(entry.path)

# Example usage
root = "path"
for item in scan_all(root):
    if item[-3:] == ".js":
        print(item)
