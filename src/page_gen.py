import os
from blocks import markdown_to_html_node
from pathlib import Path

def extract_title(markdown: str):
    split_mark = markdown.splitlines()
    for line in split_mark:
        if line.strip().startswith("# "):
            strip_line = line.strip()
            return strip_line.removeprefix("# ")    
        
    raise Exception("no header")
    

def generate_page(from_path, template_path, dest_path, basepath):
    print(f'Generating page from {from_path} to {dest_path} using {template_path}.')
    with open(from_path) as file:
        from_content = file.read()
    with open(template_path) as file:
        template_content = file.read()
    
    html_from_content = markdown_to_html_node(from_content).to_html()
    title = extract_title(from_content)
    html_page = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_from_content).replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w") as file:
        file.write(html_page)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    contents = os.listdir(dir_path_content)
    for path in contents:
        item = os.path.join(dir_path_content, path)
        if os.path.isdir(item):
            nest_dest = os.path.join(dest_dir_path, path)
            generate_pages_recursive(item, template_path, nest_dest, basepath)
        elif os.path.isfile(item):
            file_dest = os.path.join(dest_dir_path, path)
            path_obj = Path(file_dest)
            new_path = path_obj.with_suffix(".html")
            generate_page(item, template_path, new_path, basepath)
        else:
            raise Exception("invalid file type")


   
