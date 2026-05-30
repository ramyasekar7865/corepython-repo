import os
#1.Get Current working Directory
current_dir=os.getcwd()
print("Current Directory:",current_dir)

#2.List all files and directories in the current directory
files=os.listdir(current_dir)
print("Files and Directories:",files)

#3.Create a new directory
new="new"
if not os.path.exists(new):
    os.mkdir(new)#MAKE DIRECTORY
    print(f"Directory '{new}' created.")
else:
    print(f"Directory '{new}' already exists.")

#4.Rename Directory
renamed_dir="renamed_folder"
if os.path.exists(new):
    if not os.path.exists(renamed_dir):     
        os.rename(new,renamed_dir)
        print(f"Directary renamed to '{renamed_dir}'.")
    else:

        print(f"'{renamed_dir}' already exists.")
else:
    print(f"'{new}' does not exist.")
#5.Create a new file inside the directory
if os.path.exists(renamed_dir):
    file_path=os.path.join(renamed_dir,"example.txt")
    with open(file_path,"w") as f:
        f.write("Hello! This is a test file.")
    print(f"File '{file_path}' created.")
else:
    print(f"Directory '{renamed_dir}' not found.")
