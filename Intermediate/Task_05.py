from datetime import date , datetime
import os, re

path = "D:/Python Program/23rd_Dec/Intermediate/Task_05"

file_age = []

for filename in os.listdir(path):
    file_path = os.path.join(path, filename)

    match = re.search(r'\d{8}', filename)

    if match:
        file_date = datetime.strptime(match.group(), "%Y%m%d").date()

        today = date.today()

        days = (today - file_date).days
        if days > 7 :
            print(f"{filename} - {days} days old")
            file_age.append(filename)
print("Total Old Files : ",len(file_age))
