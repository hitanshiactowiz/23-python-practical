from datetime import date
import os , re

path = "D:/Python Program/23rd_Dec/Basic/Rename_files"

for filename in os.listdir(path):
    file_path = os.path.join(path, filename)
    # print(filename)

    name , ext = os.path.splitext(filename)
    # print(name,ext)

    today_date = date.today()
    dateformate = today_date.strftime("%Y%m%d")
    
    pattern = r"^\d{4}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])"

    if re.match(pattern,str(dateformate)):

        os.chdir(path) 
        rename_file = os.rename(filename,f"{name}_{dateformate}{ext}")