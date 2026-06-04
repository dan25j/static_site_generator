from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in blocks:
        if block == "":
            continue
        block = block.strip()
        filtered_blocks.append(block)
    return filtered_blocks


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    # heading: 1-6 #, then a space
    if len(lines) == 1:
        line = lines[0]
        hash_count = 0
        for char in line:
            if char == "#":
                hash_count += 1
            else:
                break
        if 1 <= hash_count <= 6 and line[hash_count:hash_count + 1] == " ":
            return BlockType.HEADING

    # code block: starts with ``` newline, ends with ```
    if block.startswith("```\n") and block.endswith("\n```"):
        return BlockType.CODE

    # quote: every line starts with >
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # unordered list: every line starts with "- "
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # ordered list: every line starts with "1. ", "2. ", etc.
    is_ordered = True
    for i, line in enumerate(lines, start=1):
        if not line.startswith(f"{i}. "):
            is_ordered = False
            break
    if is_ordered:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH