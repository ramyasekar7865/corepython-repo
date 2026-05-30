import os
file_name="thanks.txt"
if os.path.exists(file_name):
    os.remove(file_name)#Delete the file
    print(f"{file_name} has been deleted.")
else:
    print(f"{file_name} does not exist.")