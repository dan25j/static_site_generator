import os

from markdown_blocks import markdown_to_html_node

def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    # Read markdown
    with open(from_path, 'r') as f:
        markdown_content = f.read()

    # Read template
    with open(template_path, 'r') as f:
        template_content = f.read()

    # Convert markdown to HTML string
    node = markdown_to_html_node(markdown_content)
    html_content = node.to_html()

    # Extract title
    title = extract_title(markdown_content)

    # Replace placeholders
    full_html = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_content)

    # Replace absolute paths with the basepath
    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    # Ensure directory exists
    dest_dir = os.path.dirname(dest_path)
    if dest_dir != "":
        os.makedirs(dest_dir, exist_ok=True)

    # Write to file
    with open(dest_path, 'w') as f:
        f.write(full_html)


def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    raise Exception("No H1 header found in markdown")


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    # Iterate over every entry in the content directory
    for filename in os.listdir(dir_path_content):
        # Create full paths for the source and destination
        from_path = os.path.join(dir_path_content, filename)
        dest_path = os.path.join(dest_dir_path, filename)

        # Check if the entry is a file
        if os.path.isfile(from_path):
            # We only care about markdown files
            if filename.endswith(".md"):
                # Change the extension from .md to .html for the destination
                dest_html_path = dest_path.replace(".md", ".html")
                print(f"Generating page: {from_path} -> {dest_html_path}")
                
                # Pass basepath to generate_page
                generate_page(from_path, template_path, dest_html_path, basepath)
        else:
            # If it's a directory, we recurse!
            # First, ensure the directory exists in the destination folder
            os.makedirs(dest_path, exist_ok=True)
            # Pass basepath down the recursion
            generate_pages_recursive(from_path, template_path, dest_path, basepath)
