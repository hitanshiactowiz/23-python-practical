import os, re
from datetime import datetime

path = "D:/Python Program/23rd_Dec/Intermediate/Task_06"
output = os.path.join(path, "output")

for filename in os.listdir(path):

    match = re.search(r'(\d{8})', filename)

    if match:
        date = datetime.strptime(match.group(), "%Y%m%d")

        year = date.strftime("%Y")
        month = date.strftime("%B")

        folder_path = os.path.join(output, year, month)

        os.makedirs(folder_path, exist_ok=True)

        old_path = os.path.join(path, filename)
        new_path = os.path.join(folder_path, filename)

        os.rename(old_path, new_path)
