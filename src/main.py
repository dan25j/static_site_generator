from textnode import TextNode, TextType
def main():
    new_object = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    print(new_object)

if __name__ == "__main__":
    main()