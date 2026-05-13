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

def scan_zip_stop(path):
    """Yield ZIPs and PDFs in a folder, but stop recursion if any ZIP is found."""
    entries = list(os.scandir(path))  # one pass

    # Collect ZIPs and PDFs
    zips = []
    pdfs = []

    for e in entries:
        if e.is_file(follow_symlinks=False):
            name = e.name.lower()
            if name.endswith(".zip"):
                zips.append(e.path)
            elif name.endswith(".pdf"):
                pdfs.append(e.path)

    # If ZIPs exist → stop recursion and return ZIPs + PDFs
    if zips:
        for z in zips:
            yield z
        for p in pdfs:
            yield p
        return

    # Otherwise → recurse into subdirectories
    for e in entries:
        if e.is_dir(follow_symlinks=False):
            yield from scan_zip_stop(e.path)
# Example usage
root = "path"
for item in scan_all(root):
    if item[-3:] == ".js":
        print(item)
