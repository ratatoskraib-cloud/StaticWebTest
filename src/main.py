from textnode import TextNode, TextType


def main():
    test = TextNode("anchor text", TextType.LINK, "www.boot.dev")
    print(test)

main()