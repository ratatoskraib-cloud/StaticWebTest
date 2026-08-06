import sys
import shutil
from populate_public import clear_public_repop 
from page_gen import generate_pages_recursive


def main():
    #establishing base path for GitHub Pages
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    #copying files from static to cleared public
    clear_public_repop("static", "docs")
    
    generate_pages_recursive("content", "template.html", "docs", basepath)

    

    

main()

