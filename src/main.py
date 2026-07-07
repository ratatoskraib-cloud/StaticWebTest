from textnode import TextNode, TextType
print("hello world")

def main():
    test = TextNode("anchor text", TextType.LINK, "www.boot.dev")
    print(test)

main()