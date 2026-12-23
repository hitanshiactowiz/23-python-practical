from datetime import date
import os , re

path = "D:/Python Program/23rd_Dec/Intermediate/Task_04"

valid_file = []
invalid_file = []


for filename in os.listdir(path):
    file_path = os.path.join(path, filename)

    pattern = r"(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])"
    if re.search(pattern,filename):
        valid_file.append(filename)
    else:
        invalid_file.append(filename)

print("Valid File")
for file in valid_file:
    print(file)
print("Invalid File")
for file in invalid_file:
    print(file)