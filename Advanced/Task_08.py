import os, re

path = "D:/Python Program/23rd_Dec/Advanced/Task_08"

latest_file = []
duplicate_file =[]


duplicate_list = []
filename_list = []

for filename in os.listdir(path):
    file_path = os.path.join(path, filename)

    match = re.findall(r'(\d+)', filename)
    if len(match) >= 2:
        duplicate_list.append(match)
        filename_list.append(filename)

for check in range(len(duplicate_list) - 1):
    # print(duplicate_list[check])
    first = duplicate_list[check]
    second = duplicate_list[check + 1]

    if first[0] == second[0]:
        if first[1] < second[1]:
            # duplicate_file.append(duplicate_list[check])
            duplicate_file.append(filename_list[check])
        else:
            # latest_file.append(duplicate_list[check])
            latest_file.append(filename_list[check])
    else:
        # latest_file.append(duplicate_list[check])
        latest_file.append(filename_list[check])

if filename_list:
    latest_file.append(filename_list[-1])


print("Latest Files: ")
for name in latest_file:
    print(name)

print("\nDuplicate Files: ")
for name in duplicate_file:
    print(name)

print("\nTotal Unique Products: ",len(latest_file))
print("Total Duplicate Files",len(duplicate_file))