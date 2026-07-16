
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_list = []
    
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
          new_list.append(node)
          continue
        split_node = node.text.split(delimiter)
        
        if len(split_node) % 2 == 0:
            raise Exception("invalid markdown syntax")
        for i in range(len(split_node)):
                    if split_node[i] == "":
                         continue
                    elif i % 2 == 0:
                        new_list.append(TextNode(split_node[i], TextType.PLAIN))
                    else:
                        new_list.append(TextNode(split_node[i], text_type)) 
    return new_list

           
        
