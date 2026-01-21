import os

current_directory = os.getcwd()
current_file = os.path.basename(__file__)
output_file_path = os.path.join(current_directory, "Q1A.out")

current_items_in_directory = os.listdir(current_directory)
current_items_in_directory.remove(str(current_file))
python_file_directory = []
for item in current_items_in_directory:
    if ".py" in item:
        python_file_directory.append(item)
    else:
        pass
print(python_file_directory)
with open(output_file_path, 'w') as file:
    for item in python_file_directory:
        file.write(item + "\n")