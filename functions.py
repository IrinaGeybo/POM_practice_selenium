import os
import shutil
from pathlib import Path


def get_root_path(file_path):
    root_path = os.path.dirname(os.path.abspath(__file__))
    print(root_path)
    return os.path.join(root_path, file_path)


def clear_download_folder(folder_path):
    folder = Path(folder_path)
    if folder.exists():
        for item in folder.iterdir():
            if item.is_dir():
                shutil.rmtree(item)
            else:
                item.unlink()

