import re
from textnode import TextNode, TextType
from splitnodes import split_nodes_delimiter

def extract_markdown_images(text: str) -> list[tuple]:
   return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text: str) -> list[tuple]:
   return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
     new_list = []
    
     for node in old_nodes:
        
          images = extract_markdown_images(node.text)
          if images == []:
               new_list.append(node)
               continue
          remainder = node.text
          for i in range(len(images)):
               alt = images[i][0]
               url = images[i][1]
               split_node = remainder.split(f'![{alt}]({url})', 1)
               if len(split_node) != 2:
                    raise ValueError("invalid markdown, image section not closed")
               if split_node[0] != "":
                    new_list.append(TextNode(split_node[0], TextType.PLAIN))
                 
               new_list.append(TextNode(alt, TextType.IMAGE, url))
               remainder = split_node[1]
          if remainder != "":
             new_list.append(TextNode(remainder, TextType.PLAIN))
        
     return new_list
             
                       
        
    
def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
     new_list = []
    
     for node in old_nodes:
          links = extract_markdown_links(node.text)
          if links == []:
              new_list.append(node)
              continue
          remainder = node.text
          for i in range(len(links)):
               alt = links[i][0]
               url = links[i][1]
               split_node = remainder.split(f'[{alt}]({url})', 1)
               if len(split_node) != 2:
                    raise ValueError("invalid markdown, link section not closed")
               if split_node[0] != "":
                    new_list.append(TextNode(split_node[0], TextType.PLAIN))
                 
               new_list.append(TextNode(alt, TextType.LINK, url))
               remainder = split_node[1]
          if remainder != "":
               new_list.append(TextNode(remainder, TextType.PLAIN))
        
     return new_list

def text_to_textnodes(text: str) -> list[TextNode]:
     original = [TextNode(text, TextType.PLAIN)]
     original = split_nodes_delimiter(original,"**",TextType.BOLD)
     original = split_nodes_delimiter(original,"_",TextType.ITAL)
     original = split_nodes_delimiter(original, "`", TextType.CODE)
     original = split_nodes_image(original)
     original = split_nodes_link(original)
     return original
