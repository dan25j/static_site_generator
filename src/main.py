import os
import shutil
from copystatic import copy_files_recursive
from gencontent import generate_page

# Define our paths
dir_path_static = "./static"
dir_path_public = "./public"

def main():
    print("Deleting public directory...")
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)

    print("Copying static files to public directory...")
    copy_files_recursive(dir_path_static, dir_path_public)

    # Generate the index page
    print("Generating page...")
    generate_page(
        os.path.join("content", "index.md"),
        "template.html",
        os.path.join("public", "index.html")
    )

if __name__ == "__main__":
    main()