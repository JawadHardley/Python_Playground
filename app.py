from pathlib import Path
from time import ctime
import shutil

# # Define the path to the folder you want to search
# path = Path("sales")

# # Get all files directly inside the "sales" folder (non-recursive)
# # This will include only files, not subfolders
# paths = [p for p in path.iterdir() if p.is_file()]
# print("Files directly in 'sales':", paths)

# # Recursive search: find all files and folders inside "sales" and all subfolders
# # The "*" pattern matches everything inside the folder tree
# # Note: if you use "sales.*", it will only match items starting with "sales."
# all_items_recursive = list(path.rglob("*"))
# print("All files and folders recursively:", all_items_recursive)

# # Optional: if you want only files recursively, filter out directories
# all_files_recursive = [p for p in path.rglob("*") if p.is_file()]
# print("All files recursively:", all_files_recursive)


# working with files below
# working with files below
# working with files below
# working with files below
# working with files below
# working with files below


# path = Path("sales/sales.py")

# stat = path.stat()
# timer = ctime(stat.st_ctime)
# print(timer)


# txtfile = Path("sales/sales.txt")
# txtfile.write_text("wow it stope")
# print(txtfile.read_text())


# copying file below
# copying file below
# copying file below
# copying file below
# copying file below
# copying file below


source = Path("sales/sales.txt")
destination = Path.home()

# shutil.copy(source, destination)

print(destination)
