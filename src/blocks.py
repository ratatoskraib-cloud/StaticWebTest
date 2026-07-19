from enum import Enum
from htmlnode import HTMLNode, ParentNode, LeafNode
from extract import text_to_textnodes
from textnode import text_node_to_html_node

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED = "unordered list"
    ORDERED = "ordered list"

def markdown_to_blocks(markdown: str) -> list[str]:
    split_blocks = markdown.split("\n\n")
    new_blocks = []
    for block in split_blocks:
        stripped_block = block.strip()
        if stripped_block != "":
            new_blocks.append(stripped_block)        

    return new_blocks

def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0].strip() == "```" and lines[-1].strip() == "```":
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    block_nodes = []
    for block in blocks:
        type = block_to_block_type(block)
        
        if type == BlockType.CODE:
            split_block = block.split("\n")
            slice_block = split_block[1:-1]
            new_string = "\n".join(slice_block)+"\n"
            
            block_nodes.append(ParentNode("pre", [LeafNode("code", new_string)]))
            continue
        
        elif type == BlockType.HEADING:
            tag = header_tag(block)
            block = block.split(" ", maxsplit=1)[1]
            children = text_to_children(block)
        
        elif type == BlockType.ORDERED:
            children = ordered_list_items_split(block)
            tag = blocktype_to_tag(type) 
            
        elif type == BlockType.UNORDERED:
            children = unordered_list_items_split(block)
            tag = blocktype_to_tag(type) 
        
        elif type == BlockType.QUOTE:
            block = quote_to_htmlnode(block)
            children = text_to_children(block)
            tag = blocktype_to_tag(type)  

        else:
            block = block.replace("\n", " ")
            children = text_to_children(block)
            tag = blocktype_to_tag(type) 

        parent = ParentNode(tag, children)
        block_nodes.append(parent)
            
    return ParentNode("div", block_nodes)
        
        
def blocktype_to_tag(type: BlockType):
    type_to_tag = {
                    BlockType.QUOTE: "blockquote",
                    BlockType.UNORDERED: "ul",
                    BlockType.ORDERED: "ol",
                    BlockType.CODE: "pre",
                    BlockType.PARAGRAPH: "p"}
    return type_to_tag[type]
        
def header_tag(block: str) -> str:
    headers = {
                "#": "h1",
                "##": "h2",
                "###": "h3",
                "####": "h4",
                "#####": "h5",
                "######": "h6",
                }
    hash_counter = ""
    for i in range(0,6):
        if block[i] == "#":
            hash_counter += "#"
        else:
            return headers[hash_counter]
    return headers[hash_counter]


def text_to_children(text: str) -> list[HTMLNode]:
    textnodes = text_to_textnodes(text)
    children = []
    for node in textnodes:
        children.append(text_node_to_html_node(node))
    return children

def ordered_list_items_split(block: str) -> list:
    split_list = block.split("\n")
    node_list = []
    for item in split_list:
        stripped = item.split(" ", maxsplit=1)
        node_list.append(ParentNode("li", text_to_children(stripped[1])))
    return node_list

def unordered_list_items_split(block: str) -> list:
    split_list = block.split("\n")
    node_list = []
    for item in split_list:
        stripped = item[2:]
        node_list.append(ParentNode("li", text_to_children(stripped)))
    return node_list

def quote_to_htmlnode(block: str) -> ParentNode:
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        new_lines.append(line.lstrip(">").strip())
    new_string = " ".join(new_lines)
    return new_string
    