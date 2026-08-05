import os, shutil

def clear_public_repop():
    if os.path.exists("public"):
        print("emptying public directory")
        shutil.rmtree("public")
        os.mkdir("public")
    recurse_copy_to_public("static", "public")
    
        

def recurse_copy_to_public(source, destination):
    static_directory = os.listdir(source)
    for path in static_directory:
        new_source = os.path.join(source, path)
        new_destination = os.path.join(destination, path)
        if os.path.isfile(new_source):
            shutil.copy(new_source, new_destination)
        else:
            os.mkdir(new_destination)
            recurse_copy_to_public(new_source, new_destination)


