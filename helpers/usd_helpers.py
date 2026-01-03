import os
import shutil
from pxr import Usd


def get_stage_or_create(file_path: str) -> Usd.Stage:
    """Get an existing stage from disk, or create a new one if it doesn't exist."""
    if os.path.exists(file_path):
        print(f"Opening existing stage at {file_path}")
        stage = Usd.Stage.Open(file_path)
        if stage is None:
            print(f"Failed to open stage at {file_path}.\nCreating new stage.")
            stage = Usd.Stage.CreateNew(file_path)
    else:
        print(f"Creating new stage at {file_path}")
        stage = Usd.Stage.CreateNew(file_path)
    return stage


def delete_folder(folder_path: str) -> None:
    """Delete a folder and all its contents if it exists."""
    if os.path.exists(folder_path):
        shutil.rmtree(folder_path)
        print(f"Deleted folder: {folder_path}")
    else:
        print(f"Folder does not exist: {folder_path}")


def delete_local_assets(assets_folder: str = "__assets__") -> None:
    """Delete a local USD assets directory if it exists."""
    delete_folder(assets_folder)
