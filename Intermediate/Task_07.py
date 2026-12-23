from datetime import date,datetime
import os, re

path = f"D:/Python Program/23rd_Dec/Intermediate/Task_07"

check_log = []

print("Date: ",date.today())
for root, dirs, files in os.walk(path):
    for n in files:
        if files.endswith(".log"):
            fp = os.path.join(root, n)
            with open(fp,"r") as file:
                for lines in file:
                    match = re.search(r"(\d{4}-\d{2}-\d{2})", lines)
                    file_date = datetime.strptime(match.group(), "%Y-%m-%d").date()
                    today_date = date.today()

                    x = re.split("\s", lines,3)
                    time_patter = re.search(r"([0-9]|0[0-9]|1[0-9]|2[0-3]):([0-5][0-9]):([0-5][0-9])",lines)
                    check = re.findall("ERROR", lines)

                    if file_date == today_date:
                    
                        if check:
                            check_log.append(lines)
                            
                            print(f"{time_patter.group(0)} - {x[-1]}")

                file.close()

print("Total Errors : ",len(check_log))
