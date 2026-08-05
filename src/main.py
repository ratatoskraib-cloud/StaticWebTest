import os
import shutil
from populate_public import clear_public_repop 
from page_gen import generate_pages_recursive


def main():
    #copying files from static to cleared public
    clear_public_repop()
    
    generate_pages_recursive("content", "template.html", "public")

    

main()

