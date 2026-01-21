import os
file_read = input("Input python file that is in this directory:")
with open(file_read, 'r') as f:
    content = f.read()
    if "if __name__ == \"__main__\":" in content and "output_file_path = os.path.join(current_directory, \"Q1B.out\")" not in content:
        with open(file_read, 'w+') as file:
            file.write("import os\n")
            file.write("import sys\n")
            file.write(content + "\n")
            file.write("current_directory = os.getcwd()\n")
            file.write("current_file = os.path.basename(__file__)\n")
            file.write("output_file_path = os.path.join(current_directory, \"Q1B.out\")\n")
            file.write("invoking_command_parts = sys.argv\n")
            file.write("invoking_command = \" \".join(invoking_command_parts)\n")
            file.write("with open(output_file_path, 'a') as output_file:\n")
            file.write("\toutput_file.write(invoking_command + '\\n')\n")
        print("done!")
