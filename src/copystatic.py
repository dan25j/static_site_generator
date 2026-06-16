import os
import shutil

def copy_files_recursive(source_dir_path: str, dest_dir_path: str) -> None:
    # If the destination directory doesn't exist, create it
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)

    # listdir gives us all the names of the files/folders in the source
    for item in os.listdir(source_dir_path):
        from_path = os.path.join(source_dir_path, item)
        to_path = os.path.join(dest_dir_path, item)
        
        # Log the action so we can see it in the terminal
        print(f" * {from_path} -> {to_path}")

        if os.path.isfile(from_path):
            # If it's a file, we just copy it
            shutil.copy(from_path, to_path)
        else:
            # If it's a directory, we recurse (call the function again)
            copy_files_recursive(from_path, to_path)

