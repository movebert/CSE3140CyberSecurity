import hashlib
import os

q2hash = "c8a21849b46a197c3dfee10bbca91f3ae82fbd7f8f88ff5895e4f71f2871575b"

hash_dir = os.getcwd() # this will be all the files in it 

for files in os.listdir(hash_dir):
    hash_of_file = hashlib.sha256()

    with open(files, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            hash_of_file.update(chunk)
    
    final_hash_of_file = str(hash_of_file.hexdigest())
    if final_hash_of_file == q2hash:
        print(files)