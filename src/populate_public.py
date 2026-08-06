import os, shutil

def clear_public_repop(source, destination):
    if os.path.exists(destination):
        print(f"emptying {destination} directory")
        shutil.rmtree(destination)
    
    os.mkdir(destination)
    recurse_copy_to_public(source, destination)
    
        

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


