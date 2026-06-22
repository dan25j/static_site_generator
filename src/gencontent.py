import os
from markdown_blocks import markdown_to_html_node

def generate_page(from_path: str, template_path: str, dest_path: str) -> None:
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